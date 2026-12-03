#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fiel — motor local de precificação estratégica (o "fiel da balança" do seu preço).

Cuida da parte EXATA da precificação (o que precisa de conta e memória):
margem por serviço, preço mínimo viável (ponto de equilíbrio + piso), montagem
das 3 faixas (Essencial/Completo/Premium) com ancoragem, sugestão de reajuste e
o diagnóstico da tabela inteira (quem está no prejuízo / subprecificado / saudável).

Princípios:
- Só biblioteca padrão do Python. Sem rede, sem API, sem instalar nada.
- Offline e 100% local: grava tudo em .fiel/ na raiz do projeto.
- Nunca inventa preço de mercado nem custo. Faz a conta com o que o dono informou.
- O motor calcula; QUEM decide o preço e QUEM fala com o cliente é o dono.

Uso rápido:
    python3 fiel.py margem --preco 300 --custo 90
    python3 fiel.py ponto --custo 90 --margem-alvo 60
    python3 fiel.py estrutura --custo-hora 80 --horas 6 --margem 55 --valor-cliente 5000
    python3 fiel.py reajuste --preco-atual 300 --inflacao 5 --gap 20
    python3 fiel.py add --servico "Consultoria mensal" --custo 400 --preco 1500 --modelo assinatura
    python3 fiel.py tabela
    python3 fiel.py diagnostico
"""

import argparse
import csv
import math
import os
import re
import sys
import unicodedata
from datetime import datetime

# --------------------------------------------------------------------------- #
# Localização da pasta de dados (.fiel/) — âncora na raiz do projeto
# --------------------------------------------------------------------------- #


def achar_raiz():
    """Sobe a partir do diretório atual procurando .fiel/ , .git/ ou .claude/.
    Respeita CLAUDE_PROJECT_DIR quando definido. Cai no cwd se não achar nada."""
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env and os.path.isdir(env):
        return os.path.abspath(env)
    atual = os.path.abspath(os.getcwd())
    while True:
        for marca in (".fiel", ".git", ".claude"):
            if os.path.isdir(os.path.join(atual, marca)):
                return atual
        pai = os.path.dirname(atual)
        if pai == atual:
            return os.path.abspath(os.getcwd())
        atual = pai


RAIZ = achar_raiz()
DIR = os.path.join(RAIZ, ".fiel")
TABELA = os.path.join(DIR, "tabela.csv")
CAMPOS = ["slug", "servico", "modelo", "custo", "preco", "margem_pct", "atualizado_em"]

# --------------------------------------------------------------------------- #
# Utilidades
# --------------------------------------------------------------------------- #


def garantir_dir():
    os.makedirs(DIR, exist_ok=True)


def agora():
    return datetime.now().strftime("%d/%m/%Y")


def slugify(txt):
    txt = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode("ascii")
    txt = re.sub(r"[^a-zA-Z0-9]+", "-", txt).strip("-").lower()
    return txt or "servico"


def brl(v):
    """Formata número como R$ no padrão brasileiro (1.234,56)."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return "R$ 0,00"
    s = f"{v:,.2f}"
    s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {s}"


def parse_num(txt):
    """Aceita '1.500,50', '1500.50', 'R$ 1.500', '80' e devolve float."""
    if txt is None:
        return None
    s = str(txt).strip()
    s = re.sub(r"[R$\s]", "", s, flags=re.IGNORECASE)
    if not s:
        return None
    # formato BR: milhar com ponto, decimal com vírgula
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def margem_pct(preco, custo):
    """Margem sobre o preço de venda: quanto sobra de cada R$100 vendidos."""
    if not preco or preco <= 0:
        return 0.0
    return (preco - custo) / preco * 100.0


def selo(margem):
    """Semáforo honesto da saúde da margem de um serviço."""
    if margem < 0:
        return "🔴", "PREJUÍZO — você paga para trabalhar"
    if margem < 20:
        return "🟡", "margem magra — sobra pouco, risco alto"
    if margem < 40:
        return "🟢", "ok — margem de trabalho"
    return "🟢", "saudável — boa folga"


def preco_psicologico(valor):
    """Sugere um preço 'redondo psicológico' (termina em 7/9/90/97) perto do valor.
    Arredonda PARA CIMA com granularidade proporcional (dois algarismos
    significativos), então nunca fica abaixo do preço calculado nem infla mais
    do que ~um passo da escala."""
    if valor <= 0:
        return valor
    if valor < 100:
        base = math.ceil(valor)
        for _ in range(12):
            if base % 10 in (7, 9):
                return float(base)
            base += 1
        return float(base)
    # granularidade = 10^(dígitos-1): 693→10, 1066→100, 45000→1000
    valor = round(valor, 2)  # mata o epsilon de ponto flutuante
    digitos = int(math.floor(math.log10(valor)))
    passo = 10 ** (digitos - 1)
    # tolerância de 1e-9: valor já "em cima" de uma fronteira (ex.: 1600,0000002)
    # não deve pular um degrau inteiro de escala para cima.
    teto = math.ceil(valor / passo - 1e-9) * passo  # arredonda para cima nessa escala
    charme = teto - max(1, round(passo * 0.03))  # termina em 7/9/90/97
    if charme < valor:  # nunca abaixo do calculado
        charme = teto
    return float(round(charme))


def ler_tabela():
    if not os.path.exists(TABELA):
        return []
    with open(TABELA, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def gravar_tabela(linhas):
    garantir_dir()
    with open(TABELA, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        for row in linhas:
            w.writerow({k: row.get(k, "") for k in CAMPOS})


# --------------------------------------------------------------------------- #
# Comandos
# --------------------------------------------------------------------------- #


def cmd_margem(a):
    preco = parse_num(a.preco)
    custo = parse_num(a.custo)
    if preco is None or custo is None:
        print("Erro: informe --preco e --custo (ex.: --preco 300 --custo 90).")
        return 1
    m = margem_pct(preco, custo)
    ic, txt = selo(m)
    print(f"Preço:  {brl(preco)}")
    print(f"Custo:  {brl(custo)}  (custo direto + seu tempo, se você incluiu)")
    print(f"Sobra:  {brl(preco - custo)} por venda")
    print(f"Margem: {m:.0f}%  {ic} {txt}")
    if 0 <= m < 20:
        alvo = custo / (1 - 0.40)
        print(f"↑ Para uma margem de 40%, o preço precisaria ser ~{brl(alvo)}.")
    return 0


def cmd_ponto(a):
    custo = parse_num(a.custo)
    margem_alvo = parse_num(a.margem_alvo) if a.margem_alvo else 50.0
    if custo is None:
        print("Erro: informe --custo (custo total para entregar, incluindo seu tempo).")
        return 1
    if margem_alvo >= 100:
        print("Erro: --margem-alvo precisa ser menor que 100.")
        return 1
    minimo = custo / (1 - margem_alvo / 100.0)
    print(f"Custo para entregar: {brl(custo)}")
    print(f"Ponto de equilíbrio (só cobre o custo, lucro zero): {brl(custo)}")
    print(f"Preço MÍNIMO viável (margem-alvo {margem_alvo:.0f}%): {brl(minimo)}")
    print(
        f"👉 Vender abaixo de {brl(minimo)} é trabalhar por menos do que você decidiu valer."
    )
    print(f"   Sugestão psicológica perto do mínimo: {brl(preco_psicologico(minimo))}")
    return 0


def cmd_estrutura(a):
    custo_hora = parse_num(a.custo_hora)
    horas = parse_num(a.horas)
    margem = parse_num(a.margem) if a.margem else 55.0
    valor_cliente = parse_num(a.valor_cliente) if a.valor_cliente else None
    if custo_hora is None or horas is None:
        print("Erro: informe --custo-hora e --horas (ex.: --custo-hora 80 --horas 6).")
        return 1
    if margem >= 100:
        print("Erro: --margem precisa ser menor que 100.")
        return 1

    custo_base = custo_hora * horas
    completo = custo_base / (1 - margem / 100.0)  # faixa recomendada = âncora
    essencial = completo * 0.65  # entrada (menos inclusões)
    premium = completo * 2.0  # ancora o Completo por cima

    print(
        f"Custo-base do serviço: {brl(custo_base)}  ({brl(custo_hora)}/h × {horas:.0f}h)"
    )
    print(f"Margem-alvo: {margem:.0f}%\n")
    print(
        "As 3 faixas (o cliente escolhe entre 3, e o do meio é onde a maioria fica):\n"
    )
    faixas = [
        (
            "ESSENCIAL (entrada)",
            essencial,
            "o núcleo, com escopo enxuto — remove barreira de entrada",
        ),
        (
            "COMPLETO (recomendado) ⭐",
            completo,
            "a experiência cheia — é aqui que a maioria deve fechar",
        ),
        (
            "PREMIUM (âncora)",
            premium,
            "tudo + prioridade/extra — faz o Completo parecer barato",
        ),
    ]
    for nome, val, desc in faixas:
        print(f"  {nome}")
        print(
            f"    Preço calculado: {brl(val)}   →  sugestão psicológica: {brl(preco_psicologico(val))}"
        )
        print(f"    Papel: {desc}\n")

    if valor_cliente:
        teto = valor_cliente * 0.20
        print(f"Valor que o cliente GANHA com isso: {brl(valor_cliente)}")
        print(f"Teto de valor (≈20% do ganho do cliente): {brl(teto)}")
        if completo < teto:
            print(
                f"👉 Há espaço para cobrar mais: o Completo ({brl(completo)}) está bem abaixo"
            )
            print(
                "   do que o resultado vale para o cliente. Preço baseado em VALOR, não em custo."
            )
        else:
            print(
                "👉 O Completo já está no limite do que o resultado justifica — cuidado ao subir mais."
            )
    else:
        print(
            "Dica: se você souber quanto o cliente GANHA com o serviço, rode de novo com"
        )
        print(
            "      --valor-cliente <R$> para checar se dá para cobrar por VALOR (costuma dar)."
        )
    return 0


def cmd_reajuste(a):
    atual = parse_num(a.preco_atual)
    inflacao = parse_num(a.inflacao) if a.inflacao else 4.5
    gap = parse_num(a.gap) if a.gap else 0.0  # % extra por subprecificação detectada
    if atual is None:
        print("Erro: informe --preco-atual.")
        return 1
    novo_inflacao = atual * (1 + inflacao / 100.0)
    novo_total = atual * (1 + (inflacao + gap) / 100.0)
    print(f"Preço atual: {brl(atual)}")
    print(f"Só repondo a inflação ({inflacao:.1f}%): {brl(novo_inflacao)}")
    if gap > 0:
        print(
            f"Repondo inflação + fechando a defasagem (+{gap:.0f}%): {brl(novo_total)}"
        )
        print(f"   → sugestão psicológica: {brl(preco_psicologico(novo_total))}")
    else:
        print(f"   → sugestão psicológica: {brl(preco_psicologico(novo_inflacao))}")
    print("\nRegras de bom senso do reajuste:")
    print(
        "  • Reajuste no máximo 1×/ano para cliente antigo (a não ser correção grande e avisada)."
    )
    print(
        "  • Avise com antecedência (≥30 dias) e explique o porquê, sem pedir desculpas."
    )
    print("  • Cliente novo já entra no preço novo HOJE — não espere o reajuste.")
    print(
        "  • Se você nunca ouve 'tá caro', provavelmente está barato: considere o +gap."
    )
    return 0


def cmd_add(a):
    servico = a.servico.strip()
    custo = parse_num(a.custo)
    preco = parse_num(a.preco)
    if not servico or custo is None or preco is None:
        print("Erro: informe --servico, --custo e --preco.")
        return 1
    linhas = ler_tabela()
    slug = slugify(servico)
    m = margem_pct(preco, custo)
    nova = {
        "slug": slug,
        "servico": servico,
        "modelo": (a.modelo or "").strip(),
        "custo": f"{custo:.2f}",
        "preco": f"{preco:.2f}",
        "margem_pct": f"{m:.1f}",
        "atualizado_em": agora(),
    }
    achou = False
    for i, row in enumerate(linhas):
        if row.get("slug") == slug:
            linhas[i] = nova
            achou = True
            break
    if not achou:
        linhas.append(nova)
    gravar_tabela(linhas)
    ic, txt = selo(m)
    verbo = "atualizado" if achou else "cadastrado"
    print(f"✅ Serviço {verbo}: {servico}")
    print(f"   Preço {brl(preco)} · custo {brl(custo)} · margem {m:.0f}% {ic} {txt}")
    return 0


def cmd_tabela(a):
    linhas = ler_tabela()
    if not linhas:
        print("Sua tabela de preços ainda está vazia.")
        print(
            'Cadastre um serviço: python3 fiel.py add --servico "..." --custo 90 --preco 300'
        )
        return 0
    print("SUA TABELA DE PREÇOS\n")
    print(f"{'Serviço':<32} {'Preço':>13} {'Custo':>13} {'Margem':>8}")
    print("-" * 70)
    for row in linhas:
        m = float(row.get("margem_pct") or 0)
        ic, _ = selo(m)
        print(
            f"{row['servico'][:31]:<32} {brl(row['preco']):>13} {brl(row['custo']):>13} {m:>5.0f}% {ic}"
        )
    print("-" * 70)
    print(f"{len(linhas)} serviço(s). Rode 'diagnostico' para o veredito completo.")
    return 0


def cmd_diagnostico(a):
    linhas = ler_tabela()
    if not linhas:
        print("Cadastre pelo menos um serviço com 'add' antes do diagnóstico.")
        return 0
    prejuizo, magra, saudavel = [], [], []
    for row in linhas:
        m = float(row.get("margem_pct") or 0)
        if m < 0:
            prejuizo.append((row, m))
        elif m < 20:
            magra.append((row, m))
        else:
            saudavel.append((row, m))
    total = len(linhas)
    print("DIAGNÓSTICO DA SUA PRECIFICAÇÃO\n")
    print(f"Serviços na tabela: {total}")
    print(f"  🔴 no prejuízo:     {len(prejuizo)}")
    print(f"  🟡 margem magra:    {len(magra)}")
    print(f"  🟢 saudáveis:       {len(saudavel)}\n")

    if prejuizo:
        print("🔴 CORRIGIR JÁ — você está pagando para trabalhar nestes:")
        for row, m in prejuizo:
            alvo = float(row["custo"]) / (1 - 0.40)
            print(
                f"   • {row['servico']}: preço {brl(row['preco'])} < custo {brl(row['custo'])}. "
                f"Mínimo p/ 40% de margem: {brl(alvo)}."
            )
        print()
    if magra:
        print("🟡 REVISAR — sobra pouco, qualquer imprevisto vira prejuízo:")
        for row, m in magra:
            alvo = float(row["custo"]) / (1 - 0.40)
            print(f"   • {row['servico']}: margem {m:.0f}%. Para 40%: {brl(alvo)}.")
        print()
    if saudavel and not prejuizo and not magra:
        print(
            "🟢 Suas margens estão saudáveis. Próximo passo natural: teste subir o preço"
        )
        print(
            "   do serviço mais procurado — se ninguém reclamar, você estava barato.\n"
        )

    # Sinal de subprecificação global
    print("Teste do 'tá caro': se você quase NUNCA ouve 'tá caro' e fecha quase todo")
    print("orçamento na hora, seu preço está baixo demais. O certo é perder ALGUNS")
    print("negócios por preço — é sinal de que você não está entregando barato demais.")
    return 0


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #


def build_parser():
    p = argparse.ArgumentParser(
        prog="fiel.py",
        description="Fiel — motor local de precificação estratégica (stdlib, offline, 100% local).",
    )
    sub = p.add_subparsers(dest="cmd")

    s = sub.add_parser("margem", help="margem e sobra de um serviço (preço vs custo)")
    s.add_argument("--preco", required=True)
    s.add_argument("--custo", required=True)
    s.set_defaults(func=cmd_margem)

    s = sub.add_parser("ponto", help="preço mínimo viável (ponto de equilíbrio + piso)")
    s.add_argument("--custo", required=True)
    s.add_argument("--margem-alvo", dest="margem_alvo")
    s.set_defaults(func=cmd_ponto)

    s = sub.add_parser(
        "estrutura", help="monta as 3 faixas (Essencial/Completo/Premium)"
    )
    s.add_argument("--custo-hora", dest="custo_hora", required=True)
    s.add_argument("--horas", required=True)
    s.add_argument("--margem")
    s.add_argument("--valor-cliente", dest="valor_cliente")
    s.set_defaults(func=cmd_estrutura)

    s = sub.add_parser("reajuste", help="sugere novo preço (inflação + defasagem)")
    s.add_argument("--preco-atual", dest="preco_atual", required=True)
    s.add_argument("--inflacao")
    s.add_argument(
        "--gap", help="pontos percentuais extras por subprecificacao detectada"
    )
    s.set_defaults(func=cmd_reajuste)

    s = sub.add_parser("add", help="cadastra/atualiza um serviço na tabela de preços")
    s.add_argument("--servico", required=True)
    s.add_argument("--custo", required=True)
    s.add_argument("--preco", required=True)
    s.add_argument("--modelo")
    s.set_defaults(func=cmd_add)

    s = sub.add_parser(
        "tabela", help="mostra a tabela de preços com a saúde de cada margem"
    )
    s.set_defaults(func=cmd_tabela)

    s = sub.add_parser(
        "diagnostico", help="veredito da tabela inteira (prejuízo/magra/saudável)"
    )
    s.set_defaults(func=cmd_diagnostico)

    return p


def main():
    p = build_parser()
    a = p.parse_args()
    if not getattr(a, "cmd", None):
        p.print_help()
        return 0
    return a.func(a) or 0


if __name__ == "__main__":
    sys.exit(main())
