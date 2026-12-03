# Modo Diferencial — encontrar a sua vantagem real

Um diferencial de verdade não é o que **você** acha bonito — é o que faz o cliente te
escolher e o concorrente não consegue copiar de um dia pro outro. Este modo separa o
diferencial real do clichê.

## Como conduzir
1. A partir do modo **Vazio**, pegue os eixos onde você é forte e o mercado é fraco —
   esses são os **candidatos**.
2. Para cada candidato, escreva uma frase específica de diferencial (não "atendimento
   bom", mas "só atendo clínica odontológica, então sei a jornada do paciente do dente").
   `python3 scripts/baliza.py dif-add --texto "..."`
3. Passe **cada** candidato pelos **3 crivos**:
   `python3 scripts/baliza.py crivo --id N --verdade 0-3 --importa 0-3 --defensavel 0-3`

## Os 3 crivos (cada um de 0 a 3)
- **Verdade (hoje)** — isso é real **agora**, não "vou ter"? Se for aspiracional, dê 0.
  **Verdade 0 zera a força** — posicionamento aspiracional quebra no primeiro cliente.
- **Importa (ao cliente)** — o cliente **liga** pra isso na hora de escolher e pagar? Um
  diferencial verdadeiro mas que o cliente não valoriza não vende.
- **Defensável** — o concorrente **não copia** fácil? Vantagem que qualquer um copia
  amanhã não segura posição. Foco, especialização, base de dados própria, método
  registrado, comunidade, reputação acumulada — costumam ser defensáveis. "Uso a
  ferramenta X" — não é (todo mundo usa).

O motor calcula uma **força 0–100** (verdade e defensável pesam mais — é a "vantagem
injusta"), dá o semáforo (🟢 ≥70, 🟡 45–69, 🔴 <45) e aponta o porquê de um fraco.

## Mate os genéricos (table-stakes)
Estas frases descrevem **todo** concorrente, então **não diferenciam**. O motor as
sinaliza; você deve reescrevê-las em algo específico ou descartá-las:
- "atendimento de qualidade / diferenciado / personalizado"
- "preço justo / melhor custo-benefício"
- "somos os melhores / excelência / profissionalismo / compromisso / seriedade"
- "agilidade / eficiência / foco no cliente / entrega no prazo"

Se o dono insistir num genérico, pergunte: "**o que na prática** faz o seu atendimento
ser diferente? me dá um exemplo que o concorrente não conseguiria dar." O exemplo
concreto é o diferencial real; a palavra genérica é só o rótulo.

## Anti-padrões de posicionamento (evite e nomeie ao dono)
| Armadilha | Como aparece | O que dizer ao dono |
|---|---|---|
| "Para todo mundo" | Sem cliente-alvo definido | "Se é pra todo mundo, não é pra ninguém. Quem liga MAIS?" |
| Diferencial por recurso | Lista ferramenta, não resultado | "O cliente não compra a ferramenta. O que muda pra ele?" |
| Aspiracional | "Vou lançar / pretendo ter" | "Posicione no que você entrega HOJE. Roadmap não é posição." |
| Categoria de um | Inventa categoria pra fugir de comparação | "Categoria nova custa caro pra ensinar. Tem uma existente que serve?" |
| Cópia do líder | Mesma mensagem do maior | "Você não vence o líder no jogo dele. Ache terreno diferente." |
| "Melhor e mais barato" | Promete ganhar em tudo | "Escolha sua batalha. Onde você vence de forma decisiva?" |
| Por negação | "Não sou como eles" | "O que você É? O cliente lembra do que você defende, não do que ataca." |

## Se nenhum diferencial passar forte
Seja honesto: "hoje nenhuma dessas vantagens se segura — ou você ainda se parece com o
mercado". Volte ao **Vazio** e ache/escolha um eixo de espaço livre para investir e
possuir. É melhor construir um diferencial real do que fingir que já tem um.

## Saída
1–3 diferenciais pontuados, com o **mais forte** destacado como a sua vantagem principal.
Isso vira a "diferença" do enunciado (modo Enunciado) e a base da comparação (modo Prova).
