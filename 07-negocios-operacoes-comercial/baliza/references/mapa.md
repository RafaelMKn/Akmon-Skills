# Modo Mapa — mapear o campo competitivo

Objetivo: entender **contra o quê você compete de verdade** antes de tentar se diferenciar.
Sem esse mapa, o dono se compara com os concorrentes errados e briga na arena errada.

## Como conduzir a conversa
Pergunte, uma coisa de cada vez, em linguagem simples:
1. "Quando um cliente decide te contratar, **quais outras opções** ele considera?"
2. "Quem são os **concorrentes que fazem a mesma coisa** que você? (2 a 5)"
3. "Tem alguém que resolve **a mesma dor de outro jeito**?" (indiretos)
4. "E se o cliente **não contratasse ninguém** — o que ele faria?" (a alternativa invisível)

## Cadastre no motor
- O **seu negócio**:
  `python3 scripts/baliza.py add --voce --nome "Seu Negócio" --oferta "..." --preco "..." --publico "..." --forca "..." --fraqueza "..."`
- Cada **concorrente**:
  `python3 scripts/baliza.py add --nome "Concorrente" --tipo direto|indireto|status-quo --oferta "..." --preco "..." --publico "..." --forca "..." --fraqueza "..."`
- Ver o mapa: `python3 scripts/baliza.py mapa`

## Os 3 tipos de concorrente (o segredo é o 3º)
- **Diretos** (`--tipo direto`): fazem essencialmente o que você faz. Ex.: outra agência
  de tráfego, outro contador, outro dentista do bairro.
- **Indiretos** (`--tipo indireto`): resolvem a mesma dor por outro caminho. Ex.: para
  "quero mais clientes", o indireto do tráfego pago é um influenciador, um panfleto, uma
  indicação paga.
- **Alternativas invisíveis** (`--tipo status-quo`): o que quase todo mundo esquece e
  costuma ser o **maior concorrente real** — o cliente **não fazer nada**, resolver **na
  mão / com planilha**, ou **contratar alguém interno**. Muita venda não se perde para um
  concorrente; se perde para a inércia. Sempre cadastre pelo menos uma.

## O que capturar de cada player
- **Oferta**: o que ele vende, em uma linha.
- **Preço**: aproximado. Se o dono não sabe, deixe `[A CONFIRMAR]` — **não invente**.
- **Público**: para quem ele fala. (Se for "todo mundo", isso já é uma fraqueza dele.)
- **Força percebida**: no que ele é bom / por que ganham dele.
- **Fraqueza percebida**: onde ele deixa a desejar (será a sua brecha).

## Travas deste modo
- **Nunca invente** um concorrente, um preço ou um número de mercado. Pergunte; o que o
  dono não souber fica `[A CONFIRMAR]`.
- Separe o que é **fato** (dá pra provar) do que é **percepção** (o dono acha). Marque.
- A Baliza **não pesquisa a internet**. Se o dono quiser dados reais dos concorrentes
  (preços de site, avaliações, anúncios), oriente-o a usar a skill de pesquisa
  (deep-research) e depois trazer os achados pra cá.

## Saída
Um mapa com você + os concorrentes agrupados por tipo, cada um com oferta/preço/público/
força/fraqueza. Isso alimenta o modo **Vazio** (onde está o espaço livre) e o modo
**Prova** (a comparação honesta "nós × eles").
