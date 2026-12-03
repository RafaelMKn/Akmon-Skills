# Baliza — Posicionamento & Diferenciação Competitiva

**Baliza** é uma skill de Claude Code que ajuda o dono de um negócio de serviço (ou
agência, consultor, prestador, profissional liberal) a responder a pergunta que decide
toda venda: **"por que o cliente me escolhe em vez do concorrente?"**

Num mercado onde todo mundo diz "eu também uso IA / também faço automação / também sou
bom", quem não se diferencia briga por preço e some. A Baliza mapeia o campo competitivo,
acha o **espaço vazio** que ninguém ocupa, destila a sua **vantagem real e defensável** e
monta o **enunciado de posicionamento** + a **prova "nós × eles"** que você usa no site,
na bio, na proposta e na resposta de venda.

Você só conversa em português. Por baixo, a Baliza usa métodos consagrados de
posicionamento (April Dunford, Geoffrey Moore, Marty Neumeier, Jobs-to-Be-Done, Ries &
Trout e a Estratégia do Oceano Azul) — mas traduz tudo em linguagem de gente, sem jargão.

## O que ela faz (6 modos)
1. **🗺️ Mapa** — cadastra você e os concorrentes (diretos, indiretos e a alternativa
   invisível: "não fazer nada / na mão / planilha"). Nunca inventa concorrente nem preço.
2. **🕳️ Vazio** — monta a curva de valor e acha o **espaço livre**: onde o mercado é
   fraco e você é forte. Classifica cada eixo em mar vermelho / disputado / espaço livre,
   calcula quão diferente você é do mercado e sugere o que criar e possuir.
3. **💎 Diferencial** — passa cada vantagem candidata por 3 crivos (é **verdade** hoje? o
   cliente **liga**? o concorrente **não copia** fácil?) e mata os genéricos tipo
   "atendimento de qualidade". Dá uma nota de força 0–100.
4. **🎯 Enunciado** — escreve o posicionamento em frase clara + o "teste do único" + 3
   pilares de mensagem + a versão de uma frase + "o que você NÃO é".
5. **⚖️ Prova** — a tabela comparativa honesta "nós × eles" (só fatos, nunca difama) e as
   respostas prontas a "o concorrente é mais barato / maior / mais antigo".
6. **📊 Painel** — a nota honesta de força do posicionamento e onde aplicar (site, bio,
   proposta, venda, anúncio).

## Como instalar
1. Baixe e descompacte o arquivo `Baliza.zip`.
2. Copie a pasta `Baliza` para dentro de `.claude/skills/` do seu projeto (ou para
   `~/.claude/skills/Baliza` para deixá-la disponível em qualquer projeto):
   ```
   .claude/skills/Baliza/
   ```
3. Abra o Claude Code nesse projeto. Pronto — a skill é descoberta sozinha.

## Como usar
Só fale com o Claude naturalmente. Exemplos de frases que acionam a Baliza:
- "me ajuda a me posicionar — sinto que sou igual a todo mundo"
- "por que um cliente me contrataria e não o concorrente?"
- "quero achar o meu diferencial / minha proposta de valor"
- "quais são meus concorrentes e onde eu me encaixo no mercado?"
- "só perco venda no preço, me ajuda a sair disso"

**Na primeira vez**, a Baliza faz um setup rápido (4 perguntas) e guarda quem você é.
Depois é só conversar, modo a modo.

## Privacidade
Tudo fica **100% no seu computador**, na pasta `.baliza/` do seu projeto. A Baliza **não
acessa a internet** e **não envia nada** para lugar nenhum. Ela também não pesquisa seus
concorrentes sozinha — trabalha com o que você sabe (e você pode trazer dados de fora se
quiser).

## Requisitos
- Claude Code.
- Python 3 (já vem no macOS e no Linux). Nada mais a instalar — o motor usa só a
  biblioteca padrão do Python.

## Licença
MIT — veja `LICENSE`. Use, adapte e compartilhe à vontade.
