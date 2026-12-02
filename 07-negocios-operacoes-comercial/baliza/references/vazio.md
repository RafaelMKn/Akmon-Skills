# Modo Vazio — achar o espaço livre no mercado

Aqui nasce a diferenciação. A ideia: em vez de brigar onde todos brigam (o **mar
vermelho**), ache o **espaço livre** — um jeito de entregar valor que os concorrentes
não entregam e que o cliente valoriza. É o coração da Baliza.

## Passo 1 — liste os atributos (os fatores de competição)
Atributo = uma coisa pela qual o cliente compara os fornecedores. Puxe do dono 5–8
atributos que importam no ramo dele. Exemplos por ramo:
- **Agência/tráfego:** preço, especialização no nicho, relatório claro, contrato
  flexível, criativo próprio, velocidade de resposta.
- **Clínica/consultório:** localização, horário, dor no atendimento, tecnologia,
  parcelamento, especialidade, acolhimento.
- **Prestador (obra, elétrica, TI):** prazo, garantia, orçamento transparente,
  atendimento pós, portfólio, certificação.

Bons atributos são **específicos e observáveis**. "Qualidade" é vago demais — quebre em
"o que na prática faz a qualidade aqui?".

## Passo 2 — dê nota a cada player em cada atributo
Para o **seu negócio** e para **cada concorrente**, uma nota por atributo:
`python3 scripts/baliza.py nota --atributo "Relatório claro" --player "Seu Negócio" --nivel forte`
Níveis: **forte** (entrega muito bem), **medio** (ok), **fraco** (fraco), **ausente**
(nem tem). Você não precisa avaliar tudo — mas quanto mais completo, melhor o mapa.

## Passo 3 — rode o Vazio
`python3 scripts/baliza.py vazio`

O motor mostra, para cada atributo:
- **A sua nota × a média do mercado** (a "curva de valor" em texto).
- A classe do eixo:
  - 🔴 **MAR VERMELHO** — quase todos entregam bem → virou commodity, não diferencia.
    Não tente ganhar aqui; no máximo não pode ficar muito atrás.
  - 🟡 **DISPUTADO** — alguns entregam bem. Dá pra brigar, mas com esforço.
  - 🟢 **ESPAÇO LIVRE** — poucos ou ninguém entrega. **É aqui que você planta a baliza**,
    se (e só se) você entregar forte nesse eixo.
- Onde você está **acima** do mercado (candidato a diferencial) ou **abaixo** (atenção).
- O **índice de divergência**: quão diferente sua curva é da do mercado. Perto de 0 = você
  é igual a todo mundo (mar vermelho). Alto = você tem contorno próprio.
- A **sugestão ERRC** (o método do Oceano Azul, sem citar o nome):
  - **ELIMINAR** — atributos onde o mercado briga mas o cliente nem liga tanto: pare de
    gastar energia aí.
  - **REDUZIR** — o que dá pra entregar menos sem o cliente sentir falta.
  - **AUMENTAR** — onde você já está acima: invista mais e vire referência.
  - **CRIAR / POSSUIR** — onde você é forte e o mercado é fraco/ausente: **é o seu terreno**.

## A regra de ouro
> Seu posicionamento nasce onde há 🟢 **ESPAÇO LIVRE** **E** você entrega **forte**.

Se você é forte num eixo onde todos também são fortes (mar vermelho), isso **não**
diferencia — é o mínimo esperado. Se há espaço livre num eixo onde você é fraco, não
adianta reivindicar — seria aspiracional (proibido). O ponto doce é o cruzamento:
**forte para você + fraco para o mercado + importante para o cliente.**

## Travas
- **Nunca invente** a nota de um concorrente. Se o dono não sabe, deixe sem avaliar
  (aparece como "·") em vez de chutar.
- Um atributo só vira diferencial de verdade depois de passar pelos 3 crivos no modo
  **Diferencial** — o Vazio aponta os **candidatos**; o Diferencial confirma.
- Se a curva sair quase igual à do mercado (divergência baixa), seja honesto: "hoje você
  se parece muito com os concorrentes — vamos achar ou construir um eixo próprio".
