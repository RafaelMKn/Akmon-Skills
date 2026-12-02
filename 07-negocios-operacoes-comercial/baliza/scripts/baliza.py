#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Baliza — motor de Posicionamento & Diferenciação Competitiva.
Só biblioteca padrão (offline, sem rede, sem instalação). A IA conversa e
raciocina; este motor apenas GUARDA os dados do mercado e CALCULA a parte exata
(saturação de cada eixo, espaço vazio, força de um diferencial, índice de
divergência e a nota honesta de força do posicionamento). Nunca inventa dado.

Dados ficam 100% locais em .baliza/ na RAIZ do projeto:
  .baliza/config.md          (identidade — gravado no setup de 1ª execução)
  .baliza/players.csv         (o seu negócio + concorrentes + alternativas invisíveis)
  .baliza/atributos.csv       (matriz atributo × player: forte/medio/fraco/ausente)
  .baliza/diferenciais.csv    (candidatos a diferencial + os 3 crivos)
  .baliza/posicionamento.md   (o enunciado final)
"""

import os
import csv
import argparse
import unicodedata
import re


# ------------------------------------------------------------------ raiz/paths
def _sem_acento(s):
    if not s:
        return ""
    return (
        "".join(
            c
            for c in unicodedata.normalize("NFD", str(s))
            if unicodedata.category(c) != "Mn"
        )
        .lower()
        .strip()
    )


def achar_raiz():
    """Ancora .baliza/ na raiz do projeto (não dentro da pasta da skill)."""
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env and os.path.isdir(env):
        return env
    d = os.getcwd()
    while True:
        for marca in (".baliza", ".git", ".claude"):
            if os.path.isdir(os.path.join(d, marca)):
                return d
        pai = os.path.dirname(d)
        if pai == d:
            return os.getcwd()
        d = pai


RAIZ = achar_raiz()
DIR = os.path.join(RAIZ, ".baliza")
PLAYERS = os.path.join(DIR, "players.csv")
ATRIB = os.path.join(DIR, "atributos.csv")
DIFS = os.path.join(DIR, "diferenciais.csv")
POS = os.path.join(DIR, "posicionamento.md")
CONFIG = os.path.join(DIR, "config.md")


def garantir_dir():
    os.makedirs(DIR, exist_ok=True)


# ------------------------------------------------------------------ config
def ler_config():
    """Lê '- **Rótulo:** valor' do config.md, chave sem acento/minúscula."""
    cfg = {}
    if not os.path.exists(CONFIG):
        return cfg
    with open(CONFIG, encoding="utf-8") as f:
        for linha in f:
            m = re.match(r"\s*[-*]\s*\*\*(.+?):\*\*\s*(.*)", linha)
            if m:
                cfg[_sem_acento(m.group(1))] = m.group(2).strip()
    return cfg


def cfg_get(cfg, *chaves, padrao=""):
    for c in chaves:
        k = _sem_acento(c)
        if k in cfg and cfg[k]:
            return cfg[k]
    return padrao


# ------------------------------------------------------------------ csv util
def ler_csv(caminho):
    if not os.path.exists(caminho):
        return []
    with open(caminho, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def escrever_csv(caminho, linhas, campos):
    garantir_dir()
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        for row in linhas:
            w.writerow({c: row.get(c, "") for c in campos})


def prox_id(linhas):
    m = 0
    for row in linhas:
        try:
            m = max(m, int(row.get("id", 0)))
        except (ValueError, TypeError):
            pass
    return str(m + 1)


CAMPOS_PLAYER = [
    "id",
    "nome",
    "tipo",
    "voce",
    "oferta",
    "preco",
    "publico",
    "forca",
    "fraqueza",
]
CAMPOS_ATRIB = ["atributo", "player", "nivel"]
CAMPOS_DIF = ["id", "texto", "verdade", "importa", "defensavel"]


# ------------------------------------------------------------------ dinheiro BR
def parse_dinheiro(s):
    """'R$ 1.234,56' -> 1234.56 ; '2.500' -> 2500 ; devolve None se não for número."""
    if s is None:
        return None
    t = str(s).strip()
    if not t:
        return None
    t = t.replace("R$", "").replace("r$", "").strip()
    t = re.sub(r"[^\d.,]", "", t)
    if not t:
        return None
    if "," in t:  # vírgula = decimal BR
        t = t.replace(".", "").replace(",", ".")
    elif t.count(".") == 1 and len(t.split(".")[1]) == 2:
        pass  # 1234.56 já decimal
    else:
        t = t.replace(".", "")  # ponto de milhar
    try:
        return float(t)
    except ValueError:
        return None


# ------------------------------------------------------------------ escala de nível
NIVEL_PESO = {"forte": 3, "medio": 2, "fraco": 1, "ausente": 0}
NIVEL_LABEL = {3: "forte", 2: "médio", 1: "fraco", 0: "ausente"}


def norm_nivel(s):
    n = _sem_acento(s)
    if n in ("forte", "3", "alto", "alta"):
        return "forte"
    if n in ("medio", "media", "2", "meio"):
        return "medio"
    if n in ("fraco", "fraca", "1", "baixo", "baixa"):
        return "fraco"
    if n in ("ausente", "0", "nao", "nenhum", "-"):
        return "ausente"
    return None


# genéricos que NÃO contam como diferencial (table stakes / clichê)
GENERICOS = [
    "atendimento de qualidade",
    "bom atendimento",
    "atendimento diferenciado",
    "preco justo",
    "melhor preco",
    "qualidade",
    "compromisso",
    "confianca",
    "somos os melhores",
    "excelencia",
    "profissionalismo",
    "dedicacao",
    "atencao ao cliente",
    "atendimento personalizado",
    "experiencia",
    "responsabilidade",
    "seriedade",
    "agilidade",
    "eficiencia",
    "inovacao",
    "foco no cliente",
    "melhor custo beneficio",
    "entrega no prazo",
]


def eh_generico(texto):
    t = _sem_acento(texto)
    for g in GENERICOS:
        if g in t:
            return True
    return False


# ------------------------------------------------------------------ comandos
def cmd_config(args):
    cfg = ler_config()
    if not cfg:
        print("Config ainda não criado. Rode o setup de 1ª execução (setup/SETUP.md).")
        return
    print("=== Sua identidade (config.md) ===")
    for rot in ("Nome", "Negócio", "O que você vende", "Cliente-alvo", "Tom"):
        v = cfg_get(cfg, rot)
        if v:
            print(f"  {rot}: {v}")


def cmd_add(args):
    linhas = ler_csv(PLAYERS)
    if args.voce:
        # só um "você"
        for row in linhas:
            if row.get("voce") == "1":
                print(
                    "Você já está cadastrado como o seu negócio. Use --editar (remover+add) se precisar trocar."
                )
                return
    novo = {
        "id": prox_id(linhas),
        "nome": args.nome.strip(),
        "tipo": (args.tipo or ("voce" if args.voce else "direto")),
        "voce": "1" if args.voce else "",
        "oferta": (args.oferta or "").strip(),
        "preco": (args.preco or "").strip(),
        "publico": (args.publico or "").strip(),
        "forca": (args.forca or "").strip(),
        "fraqueza": (args.fraqueza or "").strip(),
    }
    linhas.append(novo)
    escrever_csv(PLAYERS, linhas, CAMPOS_PLAYER)
    quem = "SEU NEGÓCIO" if args.voce else f"concorrente ({novo['tipo']})"
    print(f"OK — cadastrado #{novo['id']} como {quem}: {novo['nome']}")


def cmd_remover(args):
    linhas = ler_csv(PLAYERS)
    removido = next((row for row in linhas if row.get("id") == str(args.id)), None)
    if not removido:
        print(f"Nada com id {args.id}.")
        return
    linhas = [row for row in linhas if row.get("id") != str(args.id)]
    escrever_csv(PLAYERS, linhas, CAMPOS_PLAYER)
    # limpa as notas de atributo órfãs do player removido (senão distorcem o Vazio)
    nome_rm = _sem_acento(removido.get("nome", ""))
    at = [a for a in ler_csv(ATRIB) if _sem_acento(a.get("player", "")) != nome_rm]
    escrever_csv(ATRIB, at, CAMPOS_ATRIB)
    print(f"Removido #{args.id} ({removido.get('nome', '')}) e suas notas de atributo.")


def cmd_mapa(args):
    linhas = ler_csv(PLAYERS)
    if not linhas:
        print(
            "Nenhum player cadastrado ainda. Cadastre o seu negócio (--voce) e os concorrentes."
        )
        return
    voce = [row for row in linhas if row.get("voce") == "1"]
    outros = [row for row in linhas if row.get("voce") != "1"]
    print("=== MAPA DO CAMPO COMPETITIVO ===")

    def mostra(row, marca=""):
        preco = row.get("preco", "")
        pv = parse_dinheiro(preco)
        precotxt = (
            (f"R$ {pv:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
            if pv is not None
            else (preco or "[A CONFIRMAR]")
        )
        print(f"  [{row['id']}] {marca}{row['nome']}  ({row.get('tipo', '')})")
        if row.get("oferta"):
            print(f"       oferta: {row['oferta']}")
        print(
            f"       preço: {precotxt}  |  público: {row.get('publico') or '[A CONFIRMAR]'}"
        )
        if row.get("forca"):
            print(f"       força:   {row['forca']}")
        if row.get("fraqueza"):
            print(f"       fraqueza:{row['fraqueza']}")

    if voce:
        print("\n-- VOCÊ --")
        for row in voce:
            mostra(row, "★ ")
    diretos = [row for row in outros if _sem_acento(row.get("tipo")) == "direto"]
    indiretos = [row for row in outros if _sem_acento(row.get("tipo")) == "indireto"]
    status = [
        row
        for row in outros
        if _sem_acento(row.get("tipo"))
        in ("status-quo", "status quo", "statusquo", "alternativa")
    ]
    resto = [row for row in outros if row not in diretos + indiretos + status]
    for titulo, grupo in (
        ("CONCORRENTES DIRETOS", diretos),
        ("CONCORRENTES INDIRETOS", indiretos),
        (
            "ALTERNATIVAS INVISÍVEIS (não fazer nada / na mão / planilha / contratar)",
            status,
        ),
        ("OUTROS", resto),
    ):
        if grupo:
            print(f"\n-- {titulo} --")
            for row in grupo:
                mostra(row)
    if not voce:
        print(
            '\n⚠ Você ainda não se cadastrou. Rode: add --voce --nome "Seu negócio" ...'
        )
    if not status:
        print(
            "\n💡 Dica: cadastre também a alternativa invisível (o cliente não fazer nada, resolver na mão,"
        )
        print(
            "   usar planilha, ou contratar alguém). Quase sempre é o seu maior concorrente real."
        )


def cmd_atributo_nota(args):
    """Define o nível de um atributo para um player: forte/medio/fraco/ausente."""
    nivel = norm_nivel(args.nivel)
    if nivel is None:
        print("Nível inválido. Use: forte | medio | fraco | ausente")
        return
    players = ler_csv(PLAYERS)
    nomes = {_sem_acento(p["nome"]): p["nome"] for p in players}
    pl = _sem_acento(args.player)
    if pl not in nomes:
        # tenta por id
        by_id = {p["id"]: p["nome"] for p in players}
        if str(args.player) in by_id:
            nome_real = by_id[str(args.player)]
        else:
            print(
                f"Player '{args.player}' não encontrado. Players: {', '.join(p['nome'] for p in players) or '(nenhum)'}"
            )
            return
    else:
        nome_real = nomes[pl]
    at = ler_csv(ATRIB)
    achou = False
    for a in at:
        if _sem_acento(a["atributo"]) == _sem_acento(args.atributo) and _sem_acento(
            a["player"]
        ) == _sem_acento(nome_real):
            a["nivel"] = nivel
            achou = True
    if not achou:
        at.append(
            {"atributo": args.atributo.strip(), "player": nome_real, "nivel": nivel}
        )
    escrever_csv(ATRIB, at, CAMPOS_ATRIB)
    print(
        f"OK — {nome_real} no atributo '{args.atributo}': {NIVEL_LABEL[NIVEL_PESO[nivel]]}"
    )


def cmd_vazio(args):
    """Strategy canvas em texto: classifica cada eixo mar-vermelho / disputado /
    espaço-livre + sugere ERRC + índice de divergência da SUA curva vs mercado."""
    players = ler_csv(PLAYERS)
    at = ler_csv(ATRIB)
    if not players or not at:
        print(
            "Preciso de players (add) e notas de atributo (nota --atributo --player --nivel) primeiro."
        )
        return
    voce_nome = next((p["nome"] for p in players if p.get("voce") == "1"), None)
    outros = [p["nome"] for p in players if p.get("voce") != "1"]
    atributos = []
    for a in at:
        if a["atributo"] not in atributos:
            atributos.append(a["atributo"])

    def nivel_de(atr, player):
        for a in at:
            if _sem_acento(a["atributo"]) == _sem_acento(atr) and _sem_acento(
                a["player"]
            ) == _sem_acento(player):
                return NIVEL_PESO.get(a["nivel"], 0)
        return None  # não avaliado

    print("=== ESPAÇO VAZIO NO MERCADO (curva de valor) ===\n")
    print(
        "Legenda de nível: forte=3 médio=2 fraco=1 ausente=0  •  '·' = ainda não avaliado\n"
    )
    divergencia_total = 0
    divergencia_conta = 0
    errc = {"eliminar": [], "reduzir": [], "aumentar": [], "criar": []}
    for atr in atributos:
        niveis_outros = [nivel_de(atr, o) for o in outros]
        niveis_outros = [n for n in niveis_outros if n is not None]
        media_mercado = (
            (sum(niveis_outros) / len(niveis_outros)) if niveis_outros else None
        )
        n_voce = nivel_de(atr, voce_nome) if voce_nome else None
        sum(1 for n in niveis_outros if n >= 3)
        cobrem = sum(1 for n in niveis_outros if n >= 2)  # médio ou forte
        total = len(niveis_outros)
        # classificação do eixo
        if total == 0:
            classe = "❔ sem dados dos concorrentes"
        elif total and cobrem / total >= 0.75:
            classe = "🔴 MAR VERMELHO (quase todos entregam — vira commodity)"
        elif total and cobrem / total >= 0.4:
            classe = "🟡 DISPUTADO (alguns entregam bem)"
        else:
            classe = "🟢 ESPAÇO LIVRE (poucos/ninguém entrega — chance de posse)"
        vtxt = NIVEL_LABEL[n_voce] if n_voce is not None else "·"
        mtxt = f"{media_mercado:.1f}" if media_mercado is not None else "·"
        print(f"• {atr}")
        print(f"    você: {vtxt}   média do mercado: {mtxt}   {classe}")
        # divergência (só onde há os dois lados)
        if n_voce is not None and media_mercado is not None:
            dif = n_voce - media_mercado
            divergencia_total += abs(dif)
            divergencia_conta += 1
            if dif >= 1.0:
                print(
                    f"    ↳ você está ACIMA do mercado aqui (+{dif:.1f}) — candidato a diferencial"
                )
            elif dif <= -1.0:
                print(f"    ↳ você está ABAIXO do mercado aqui ({dif:.1f})")
        # sugestão ERRC (cadeia mutuamente exclusiva — cada eixo cai em no máximo 1 balde)
        if media_mercado is not None:
            if n_voce is not None and n_voce >= 3 and media_mercado <= 1.5:
                errc["criar"].append(atr)  # você forte onde o mercado é fraco/ausente
            elif n_voce is not None and (n_voce - media_mercado) >= 1.0:
                errc["aumentar"].append(
                    atr
                )  # você acima do mercado — estica a vantagem
            elif media_mercado >= 2.5 and (n_voce is None or n_voce <= 1):
                errc["eliminar"].append(
                    atr
                )  # mar vermelho e você fraco — não brigue aqui
            elif media_mercado >= 2.5 and n_voce == 2:
                errc["reduzir"].append(
                    atr
                )  # mar vermelho, você no meio — reduza ao mínimo
        print()

    if divergencia_conta:
        idx = divergencia_total / divergencia_conta
        print(
            f"── Índice de divergência (quão diferente sua curva é da do mercado): {idx:.2f} de 3.00"
        )
        if idx < 0.6:
            print(
                "   ⚠ Sua curva está quase igual à do mercado (mar vermelho). Falta contorno próprio."
            )
        elif idx < 1.2:
            print("   🟡 Alguma diferença — dá pra afiar mais.")
        else:
            print(
                "   🟢 Curva com contorno próprio — você já se separa do mercado em vários eixos."
            )
    print("\n── Sugestão ERRC (Blue Ocean) — o que fazer com cada eixo:")
    rot = {
        "eliminar": "ELIMINAR (o mercado briga aqui e o cliente nem liga tanto)",
        "reduzir": "REDUZIR",
        "aumentar": "AUMENTAR (você já está acima — invista mais)",
        "criar": "CRIAR/POSSUIR (você forte onde ninguém está — plante sua baliza aqui)",
    }
    algum = False
    for k in ("criar", "aumentar", "eliminar", "reduzir"):
        if errc[k]:
            algum = True
            print(f"   {rot[k]}: {', '.join(sorted(set(errc[k])))}")
    if not algum:
        print(
            "   (avalie mais atributos p/ você e p/ os concorrentes para o ERRC aparecer)"
        )
    print(
        "\nRegra de ouro: seu posicionamento nasce onde há 🟢 ESPAÇO LIVRE e você entrega forte."
    )


def cmd_dif_add(args):
    difs = ler_csv(DIFS)
    novo = {
        "id": prox_id(difs),
        "texto": args.texto.strip(),
        "verdade": "",
        "importa": "",
        "defensavel": "",
    }
    difs.append(novo)
    escrever_csv(DIFS, difs, CAMPOS_DIF)
    aviso = (
        "  ⚠ parece genérico/table-stakes — só vale se você provar que é ESPECÍFICO e verdadeiro."
        if eh_generico(args.texto)
        else ""
    )
    print(f"OK — diferencial candidato #{novo['id']}: {novo['texto']}{aviso}")
    print(
        "Agora passe pelos 3 crivos: crivo --id {0} --verdade 0-3 --importa 0-3 --defensavel 0-3".format(
            novo["id"]
        )
    )


def _n03(v):
    try:
        n = int(v)
        return max(0, min(3, n))
    except (ValueError, TypeError):
        return None


def cmd_dif_crivo(args):
    difs = ler_csv(DIFS)
    alvo = next((d for d in difs if d["id"] == str(args.id)), None)
    if not alvo:
        print(f"Nada com id {args.id}. Liste com: diferenciais")
        return
    for campo, val in (
        ("verdade", args.verdade),
        ("importa", args.importa),
        ("defensavel", args.defensavel),
    ):
        if val is not None:
            n = _n03(val)
            if n is None:
                print(f"Valor de --{campo} inválido (use 0 a 3).")
                return
            alvo[campo] = str(n)
    escrever_csv(DIFS, difs, CAMPOS_DIF)
    print(f"OK — crivos de #{alvo['id']} atualizados.")
    cmd_diferenciais(args)


def _forca_dif(d):
    """Força 0-100 a partir dos 3 crivos (verdade/importa/defensável), 0-3 cada.
    Verdade é porta: se 0, o diferencial é falso/aspiracional -> força 0."""
    try:
        v = int(d.get("verdade") or -1)
        i = int(d.get("importa") or -1)
        de = int(d.get("defensavel") or -1)
    except ValueError:
        return None
    if v < 0 or i < 0 or de < 0:
        return None
    if v == 0:
        return 0  # não é verdade hoje = não é diferencial (anti-aspiracional)
    # pesos: verdade e defensável pesam mais (a "vantagem injusta")
    bruto = v * 3 + i * 3 + de * 4  # máx 9+9+12? não: 3*3+3*3+3*4 = 9+9+12=30
    return round(bruto / 30 * 100)


def cmd_diferenciais(args):
    difs = ler_csv(DIFS)
    if not difs:
        print('Nenhum diferencial candidato ainda. Cadastre com: dif-add --texto "..."')
        return
    print("=== DIFERENCIAIS (passados pelos 3 crivos) ===")
    print(
        "Crivos: [V]erdade hoje · [I]mporta ao cliente · [D]efensável (concorrente não copia fácil) — 0 a 3 cada\n"
    )
    avaliados = []
    for d in difs:
        f = _forca_dif(d)
        gen = eh_generico(d["texto"])
        if f is None:
            print(f"  [{d['id']}] {d['texto']}")
            print(
                f"        ⏳ falta passar pelos crivos — crivo --id {d['id']} --verdade _ --importa _ --defensavel _"
            )
            continue
        if f >= 70:
            sem = "🟢"
        elif f >= 45:
            sem = "🟡"
        else:
            sem = "🔴"
        avaliados.append((f, d))
        vt = d.get("verdade", "·")
        it = d.get("importa", "·")
        dt = d.get("defensavel", "·")
        print(f"  [{d['id']}] {sem} força {f}/100   (V{vt} I{it} D{dt})   {d['texto']}")
        obs = []
        if int(d.get("verdade") or 0) == 0:
            obs.append("NÃO é verdade hoje (aspiracional) → não é diferencial")
        if int(d.get("importa") or 0) <= 1:
            obs.append("o cliente quase não liga pra isso")
        if int(d.get("defensavel") or 0) <= 1:
            obs.append("fácil de copiar → não segura vantagem")
        if gen:
            obs.append("texto genérico (table-stakes) — precisa ficar ESPECÍFICO")
        if obs:
            print(f"        ⚠ {'; '.join(obs)}")
    if avaliados:
        avaliados.sort(reverse=True, key=lambda x: x[0])
        topo = avaliados[0]
        print(
            f"\n➜ Vantagem mais forte hoje: [{topo[1]['id']}] {topo[1]['texto']} (força {topo[0]}/100)"
        )
        fortes = [d for f, d in avaliados if f >= 70]
        if not fortes:
            print(
                "  ⚠ Nenhum diferencial passou forte (≥70). Ou afine os crivos com honestidade,"
            )
            print(
                "    ou volte ao Vazio e ache um eixo de espaço livre que você entregue de verdade."
            )


def _tem_posicionamento():
    return os.path.exists(POS) and os.path.getsize(POS) > 0


def cmd_pos_set(args):
    garantir_dir()
    cfg = ler_config()
    negocio = args.negocio or cfg_get(cfg, "Negócio", "Nome") or "[SEU NEGÓCIO]"
    campos = {
        "para": args.para or "[cliente-alvo]",
        "situacao": args.situacao or "[a situação/dor do cliente]",
        "categoria": args.categoria or "[categoria]",
        "beneficio": args.beneficio or "[o benefício único]",
        "alternativa": args.alternativa or "[a alternativa de hoje]",
        "prova": args.prova or "[a prova/motivo]",
    }
    moore = (
        f"Para {campos['para']} que {campos['situacao']}, "
        f"{negocio} é o(a) {campos['categoria']} que {campos['beneficio']}. "
        f"Diferente de {campos['alternativa']}, {negocio} {campos['prova']}."
    )
    onliness = f"{negocio} é o(a) único(a) {campos['categoria']} que {campos['beneficio']} para {campos['para']}."
    faltando = [k for k, v in campos.items() if v.startswith("[")]
    linhas = [
        "# Posicionamento — Baliza\n",
        "## Enunciado (formato Moore)\n",
        moore + "\n",
        "\n## Teste do único (Onliness — Neumeier)\n",
        onliness + "\n",
        "\n## Componentes\n",
    ]
    rot = {
        "para": "Cliente-alvo (quem liga mais)",
        "situacao": "Situação/dor",
        "categoria": "Categoria de mercado",
        "beneficio": "Benefício único",
        "alternativa": "Principal alternativa de hoje",
        "prova": "Prova/motivo da diferença",
    }
    for k in ("para", "situacao", "categoria", "beneficio", "alternativa", "prova"):
        linhas.append(f"- **{rot[k]}:** {campos[k]}\n")
    if faltando:
        linhas.append("\n## ⚠ Ainda falta preencher\n")
        for k in faltando:
            linhas.append(f"- {rot[k]} → [A PREENCHER]\n")
    with open(POS, "w", encoding="utf-8") as f:
        f.writelines(linhas)
    print("=== POSICIONAMENTO GRAVADO ===\n")
    print(moore + "\n")
    print("Teste do único:")
    print("  " + onliness)
    if faltando:
        print(f"\n⚠ Ainda falta preencher: {', '.join(rot[k] for k in faltando)}")
        print("  Preencha tudo antes de considerar o posicionamento pronto.")


def cmd_pos_show(args):
    if not _tem_posicionamento():
        print(
            "Sem posicionamento ainda. Monte com: posicionamento-set --para ... --categoria ... etc."
        )
        return
    with open(POS, encoding="utf-8") as f:
        print(f.read())


def cmd_painel(args):
    players = ler_csv(PLAYERS)
    difs = ler_csv(DIFS)
    at = ler_csv(ATRIB)
    cfg = ler_config()
    print("=== PAINEL DA BALIZA ===")
    negocio = cfg_get(cfg, "Negócio", "Nome")
    if negocio:
        print(f"Negócio: {negocio}")
    voce = [p for p in players if p.get("voce") == "1"]
    concs = [p for p in players if p.get("voce") != "1"]
    print(
        f"Você cadastrado: {'sim' if voce else 'NÃO ⚠'}   •   Concorrentes: {len(concs)}   •   Atributos avaliados: {len(set(a['atributo'] for a in at))}"
    )

    # nota honesta de força do posicionamento
    fortes = [d for d in difs if (_forca_dif(d) or 0) >= 70]
    tem_dif_forte = len(fortes) >= 1
    cliente_ok = bool(
        voce
        and voce[0].get("publico")
        and _sem_acento(voce[0]["publico"])
        not in ("todos", "todo mundo", "qualquer um", "geral")
    )
    tem_pos = _tem_posicionamento()
    pos_completo = False
    if tem_pos:
        with open(POS, encoding="utf-8") as f:
            pos_completo = "[A PREENCHER]" not in f.read()

    pontos = sum([tem_dif_forte, cliente_ok, tem_pos, pos_completo])
    print("\n-- Nota honesta de força do posicionamento --")
    print(
        f"  Diferencial forte (≥70): {'✓' if tem_dif_forte else '✗ (nenhum passou os crivos)'}"
    )
    print(f"  Cliente-alvo específico (não 'todos'): {'✓' if cliente_ok else '✗'}")
    print(f"  Enunciado montado: {'✓' if tem_pos else '✗'}")
    print(f"  Enunciado completo (sem lacuna): {'✓' if pos_completo else '✗'}")
    if pontos >= 4:
        print(
            "\n  🟢 FORTE — posicionamento claro, defensável e específico. Pronto para aplicar."
        )
    elif pontos >= 2:
        print(
            "\n  🟡 MODERADO — funciona, mas tem lacuna. Afine o que está com ✗ acima."
        )
    else:
        print(
            "\n  🔴 PRECISA TRABALHAR — ainda genérico/incompleto. Não saia divulgando assim."
        )

    print("\n-- Onde aplicar (quando estiver 🟢/🟡) --")
    print("  • headline do site  • bio de redes  • abertura de proposta")
    print(
        "  • resposta de venda a 'por que você e não o concorrente X?'  • gancho de anúncio"
    )
    print("\n-- Passar o bastão --")
    print("  → Verbo: escreve a copy a partir deste posicionamento")
    print("  → Fachada: coloca a headline/posicionamento no site")
    print("  → Forja / Esteira: usam a diferença na oferta e na venda")


# ------------------------------------------------------------------ CLI
def main():
    p = argparse.ArgumentParser(
        prog="baliza", description="Motor de posicionamento e diferenciação — Baliza"
    )
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("config", help="mostra sua identidade do config.md").set_defaults(
        func=cmd_config
    )

    a = sub.add_parser("add", help="cadastra o seu negócio (--voce) ou um concorrente")
    a.add_argument("--nome", required=True)
    a.add_argument("--voce", action="store_true", help="marca como o SEU negócio")
    a.add_argument(
        "--tipo", help="direto | indireto | status-quo (alternativa invisível)"
    )
    a.add_argument("--oferta")
    a.add_argument("--preco")
    a.add_argument("--publico")
    a.add_argument("--forca")
    a.add_argument("--fraqueza")
    a.set_defaults(func=cmd_add)

    r = sub.add_parser("remover", help="remove um player pelo id")
    r.add_argument("--id", required=True)
    r.set_defaults(func=cmd_remover)

    sub.add_parser("mapa", help="mostra o mapa do campo competitivo").set_defaults(
        func=cmd_mapa
    )

    n = sub.add_parser(
        "nota", help="nota de um atributo p/ um player: forte|medio|fraco|ausente"
    )
    n.add_argument("--atributo", required=True)
    n.add_argument("--player", required=True, help="nome ou id do player")
    n.add_argument("--nivel", required=True)
    n.set_defaults(func=cmd_atributo_nota)

    sub.add_parser(
        "vazio", help="acha o espaço vazio (curva de valor + ERRC + divergência)"
    ).set_defaults(func=cmd_vazio)

    da = sub.add_parser("dif-add", help="cadastra um diferencial candidato")
    da.add_argument("--texto", required=True)
    da.set_defaults(func=cmd_dif_add)

    dc = sub.add_parser("crivo", help="passa um diferencial pelos 3 crivos (0-3 cada)")
    dc.add_argument("--id", required=True)
    dc.add_argument("--verdade")
    dc.add_argument("--importa")
    dc.add_argument("--defensavel")
    dc.set_defaults(func=cmd_dif_crivo)

    sub.add_parser(
        "diferenciais", help="lista diferenciais com força e semáforo"
    ).set_defaults(func=cmd_diferenciais)

    ps = sub.add_parser(
        "posicionamento-set", help="monta e grava o enunciado de posicionamento"
    )
    for c in (
        "negocio",
        "para",
        "situacao",
        "categoria",
        "beneficio",
        "alternativa",
        "prova",
    ):
        ps.add_argument("--" + c)
    ps.set_defaults(func=cmd_pos_set)

    sub.add_parser("posicionamento", help="mostra o enunciado gravado").set_defaults(
        func=cmd_pos_show
    )
    sub.add_parser(
        "painel", help="resumo + nota honesta de força + onde aplicar"
    ).set_defaults(func=cmd_painel)

    args = p.parse_args()
    if not getattr(args, "cmd", None):
        p.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
