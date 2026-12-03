# Fiel — precificação estratégica

**O "fiel da balança" do seu preço.** O fiel é a agulha que aponta o ponto de
equilíbrio de uma balança. Precificar bem é exatamente isso: achar o ponto entre
**barato demais** (você trabalha muito e sobra pouco) e **caro demais** (o cliente
foge). A Fiel é a skill que cuida do seu **preço** — o número, a estrutura das faixas,
a psicologia de apresentá-lo, o reajuste na hora certa e a defesa do preço na objeção.

Você conversa em português normal. A IA faz as perguntas, roda as contas num programa
local e te devolve preço com raciocínio — nunca um número solto "porque sim".

---

## O que ela faz (6 modos)

1. **Diagnóstico** — "meu preço está certo?" Mostra a margem de cada serviço e aponta
   quem está no prejuízo, quem está com margem magra e quem está saudável.
2. **Modelo** — te ajuda a escolher COMO cobrar: por hora, por pacote, por valor, por
   assinatura, por comissão ou híbrido.
3. **Estruturar** — monta sua tabela em 3 faixas (Essencial · Completo · Premium) com
   ancoragem, a partir do seu custo real e da margem que você quer.
4. **Vender o preço** — te ensina a APRESENTAR o preço sem gaguejar nem se desculpar,
   para ele soar justo.
5. **Reajuste** — decide quando e quanto aumentar, e escreve o aviso ao cliente no seu tom.
6. **Objeção** — responde ao "tá caro" e ao pedido de desconto sem você se entregar.

---

## Como instalar

1. Descompacte o arquivo `Fiel.zip`.
2. Copie a pasta `Fiel` para dentro de `.claude/skills/` do seu projeto (ou para
   `~/.claude/skills/` para tê-la em qualquer projeto). O caminho final fica assim:
   ```
   .claude/skills/Fiel/
   ├── SKILL.md
   ├── scripts/fiel.py
   ├── references/
   └── setup/
   ```
3. Abra o Claude Code nesse projeto e diga algo como **"quanto devo cobrar pelo meu
   serviço?"** ou **"meu preço está certo?"**. A Fiel desperta sozinha.

Na primeira vez, ela faz um setup rápido (nome, negócio, o que vende, custo-hora,
margem-alvo, tom) e guarda tudo em `.fiel/config.md` na raiz do seu projeto. Depois
disso a pasta de setup se apaga sozinha.

---

## Como usar (frases que despertam a Fiel)

- "Quanto devo cobrar pelo [serviço]?"
- "Acho que estou cobrando barato demais."
- "Como monto meus pacotes / minha tabela de preços?"
- "Preciso aumentar meu preço, como faço?"
- "O cliente achou caro / me pediram desconto."
- "Cobro por hora ou por pacote?"
- "Estou tendo prejuízo em cada job."

Você só conversa. A Fiel faz as contas e te entrega o preço com o porquê.

---

## O que a Fiel NUNCA faz

- **Nunca inventa** preço de concorrente nem "preço de mercado" — ela trabalha com os
  números reais que você informa. Se faltar dado, ela pergunta.
- **Nunca te empurra** a cobrar barato para "não perder o cliente".
- **Nunca dá um número sem mostrar a conta.**
- **Nunca decide por você nem fala com o cliente** — ela sugere; você decide e você envia.
- **Não é contador nem advogado.** Imposto/regime é outra skill; contrato é outra skill.
- **Seus dados ficam 100% no seu computador**, na pasta `.fiel/`. Nada sai da máquina.

---

## Requisitos

- Claude Code instalado.
- Python 3 (já vem no Mac e em Linux; no Windows, instale de python.org). A Fiel só usa
  a biblioteca padrão — nada para instalar, sem internet, sem API.

---

## Licença

MIT — use, adapte e compartilhe à vontade. Veja `LICENSE`.

Feito para a comunidade **Maestria Academy**.
