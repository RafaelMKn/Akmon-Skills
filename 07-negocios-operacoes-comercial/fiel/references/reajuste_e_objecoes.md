# Reajuste de preço + defesa contra objeção

Duas horas decisivas do preço: **subir** (sem perder o cliente) e **defender** (sem
se entregar no desconto). As duas se resolvem com valor e firmeza, nunca com medo.

---

## §1 — Reajuste: quando e quanto subir

### Sinais de que está na hora de subir
- Você **quase nunca ouve "tá caro"** e fecha quase todo orçamento na hora → barato.
- Sua **agenda está cheia** / você recusa trabalho por falta de tempo → a demanda
  passou do preço; suba.
- Seus **custos subiram** (inflação, ferramentas, equipe) e o preço ficou parado.
- Você **melhorou** (mais experiência, mais resultado, portfólio maior) e cobra igual
  a quando começou.
- A **margem** de um serviço caiu para a zona magra/prejuízo (veja no `diagnostico`).

### Quanto subir
- Rode `python3 scripts/fiel.py reajuste --preco-atual <R$> --inflacao <%> [--gap <pp>]`.
  - `--inflacao`: só repõe o poder de compra (o mínimo para não empobrecer).
  - `--gap`: pontos percentuais **extras** para fechar a defasagem quando você
    descobriu que estava barato (comece com 10–20; defasagem grande pode pedir mais,
    em etapas).
- **Cliente novo entra no preço novo HOJE.** Não espere "a data do reajuste" para
  quem ainda vai fechar — isso é dinheiro deixado na mesa.
- **Cliente antigo:** reajuste no máx. 1×/ano (fora correção grande e avisada). Se a
  defasagem for enorme, suba em **degraus** (ex.: +15% agora, +15% em 6 meses) em vez
  de um susto de uma vez.

### Como avisar (regras da mensagem)
- **Avise com antecedência** (≥30 dias). Ninguém gosta de ser pego de surpresa.
- **Não peça desculpas.** Reajuste é normal e legítimo. Tom firme e cordial.
- **Ancore em valor/melhoria**, não em "meus custos subiram" (isso é problema seu, não
  argumento para o cliente). Prefira: "para manter a qualidade e os resultados que a
  gente vem entregando".
- **Reforce o que ele ganha** por continuar, e (se couber) ofereça travar o preço
  atual por mais X meses se ele renovar/antecipar — recompensa a fidelidade.

**Molde de mensagem de reajuste (adapte ao tom do dono):**
> Oi, [nome]! Passando para avisar com antecedência: a partir de [data, ≥30 dias], o
> valor do [serviço] passa a ser [novo preço]. Nesse tempo todo a gente evoluiu bastante
> no [resultado que entrega], e esse ajuste mantém esse nível de entrega para você.
> Você segue com [benefícios]. Qualquer dúvida, é só me chamar — obrigado pela parceria!

---

## §2 — Objeção: "tá caro" / pedido de desconto

**Primeiro, diagnostique.** "Tá caro" quase nunca é sobre o preço — é sobre uma dessas
quatro coisas. Descubra qual antes de responder:

| O que ele diz | O que costuma significar | Como responder |
|---|---|---|
| "Tá caro" (mas com interesse) | Não enxergou o **valor** ainda | Reancore no resultado: quanto ele ganha/economiza. Não baixe o preço — aumente o valor percebido. |
| "Não tenho esse valor agora" | **Orçamento/fluxo** de caixa | Ofereça **parcelamento**, a faixa **Essencial**, ou começar por um escopo menor. O preço não muda, a forma de pagar sim. |
| "Fulano cobra menos" | **Comparação** com concorrente | Mostre a diferença de entrega/risco. "Barato sai caro" quando o resultado não vem. Não entre na guerra de preço. |
| "Vou pensar" / some | **Enrolação** para adiar/dizer não | Facilite a decisão, crie um motivo para agir agora (agenda, condição por tempo limitado real). Pergunte o que falta para ser um sim. |

### A regra de ouro do desconto
**Nunca dê desconto de graça.** Todo abatimento no preço precisa de uma
**contrapartida** — senão você ensina o cliente a sempre pedir, e desvaloriza o
trabalho de quem pagou cheio.

Troque desconto por:
- **Menos escopo** ("consigo esse valor entregando X em vez de X+Y").
- **Pagamento à vista** ou antecipado.
- **Prazo maior** / entrar na sua janela mais folgada.
- **Fechar hoje** (condição válida por tempo real, não inventado).
- **Compromisso maior** (contrato de 6/12 meses em vez de mês a mês).
- **Indicação** de 2 clientes, ou um **depoimento** em vídeo.

**Molde de resposta ao "tá caro" (adapte ao tom do dono):**
> Entendo! Deixa eu te mostrar uma coisa: esse trabalho costuma [resultado concreto
> que ele ganha]. Por isso o investimento é [preço] — ele se paga em [tempo/forma].
> Se o momento pede um passo menor, a gente pode começar pela faixa [Essencial] e você
> sobe depois. O que faz mais sentido para você agora?

### Nunca faça
- ❌ Baixar o preço no susto assim que ouve "tá caro".
- ❌ Justificar o preço com o seu esforço em vez do resultado do cliente.
- ❌ Dar desconto sem tirar nada em troca.
- ❌ Falar mal do concorrente barato — mostre a diferença de valor, com classe.
- ❌ Tratar todo "tá caro" como fim de papo: na maioria das vezes é um pedido de "me
  convença do valor".
