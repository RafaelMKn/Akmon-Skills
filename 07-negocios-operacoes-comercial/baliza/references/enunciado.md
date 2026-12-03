# Modo Enunciado — escrever o posicionamento

Agora vira frase. O enunciado é a **fonte da verdade** do posicionamento: dele saem a
headline do site, a bio, a abertura de proposta e a resposta de venda. Uma ideia, clara.

## Monte com o motor
`python3 scripts/baliza.py posicionamento-set --para "..." --situacao "..." --categoria "..." --beneficio "..." --alternativa "..." --prova "..."`

Os campos (todos vêm dos modos anteriores):
- **--para** = o cliente que mais liga (do modo Mapa/Vazio). Específico, não "todo mundo".
- **--situacao** = a dor/situação dele, nas palavras DELE.
- **--categoria** = como você se apresenta (categoria existente ou subcategoria; evite
  inventar categoria nova).
- **--beneficio** = o resultado principal que você entrega (não o recurso — o resultado).
- **--alternativa** = a maior alternativa de hoje (muitas vezes "não fazer nada" ou "uma
  agência genérica").
- **--prova** = por que você é diferente dessa alternativa (o seu diferencial mais forte
  do modo Diferencial).

## Sai em dois formatos
- **Frase completa:** "Para [cliente] que [situação], [negócio] é o [categoria] que
  [benefício]. Diferente de [alternativa], [negócio] [prova]."
- **Teste do único:** "[negócio] é o único [categoria] que [diferença] para [cliente]."
  → Se a palavra **"único"** soar forçada/falsa, **pare**: você ainda não tem terreno
  próprio. Volte ao Vazio/Diferencial. O teste do único é o freio de honestidade.

## Complete à mão (a IA escreve, o dono aprova)
Depois de gerar a frase, acrescente na conversa (e, se quiser, no arquivo
`.baliza/posicionamento.md`):

1. **3 pilares de mensagem** — as 3 ideias que você vai repetir em todo lugar. Cada pilar
   = um benefício/tema de valor com uma prova. Ex.: (a) "só de dentista" → mostra domínio
   do nicho; (b) "retorno em 1 página" → tira o medo de gastar às cegas; (c) "sem fidelidade"
   → tira o risco. São os 3 recados que grudam.

2. **A versão de uma frase (20–30 palavras)** — o jeito mais simples de dizer o que você
   é, pra quem e por que importa. É o que vai na bio e na headline. Ex.: "Tráfego pago só
   pra clínica de odontologia: trago paciente e mostro em 1 página se está valendo — sem
   fidelidade."

3. **O que você NÃO é (a fronteira)** — 3 frases de "não é pra nós". Isso **afia** o
   posicionamento: quem tenta agradar todo mundo não posiciona ninguém. Ex.: "Não sou pra
   quem quer o mais barato do mercado. Não atendo qualquer segmento — só odontologia. Não
   prometo viralizar; prometo agenda cheia."

## Regras
- **Fale a língua do cliente**, não o jargão de marketing. "Trago paciente" > "otimizo a
  jornada de conversão do funil".
- **Simplicidade vence.** Se precisa de dois parágrafos pra explicar, não grudou.
- **Baseado no que entrega hoje.** Nada de aspiracional.
- **A IA propõe; o dono aprova.** É a voz do negócio, não a sua.

## Saída
O enunciado gravado em `.baliza/posicionamento.md` + os 3 pilares + a frase única + a
fronteira. Passa para o modo **Prova** (a comparação "nós × eles") e para o **Painel**.
