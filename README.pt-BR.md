<p align="center">
  <img src="assets/banner.png" alt="Akmon Skills: o ferreiro Hefesto em gravura ASCII atrás do nome" width="720">
</p>

# Akmon Skills

[Read the English README](README.md)

> **Akmon** (grego *ákmōn*, "bigorna"): a bigorna onde as skills são forjadas.

Oficina de **Agent Skills** para harnesses de IA (**Google Antigravity**, **Claude Code**, **Codex**, **OpenClaw**, **Hermes**). Cada peça sai de operação real, é saneada na bancada e fica pronta para ser levada à forja de quem for usar.

**Peças no estoque:** 219 skills em 8 bancadas temáticas.

## Skill padrão editável: `akmon`

[`akmon`](05-dev-harness-cli/akmon/SKILL.md) é a skill **padrão**: escolhe qual skill rodar e anuncia a escolha em uma linha, e pode ficar ativa em toda requisição se você quiser. É **editável**: vem como template cobrindo o catálogo inteiro, e a sua IA o adapta ao seu estilo de trabalho.

### Comece por aqui: cole este prompt na sua IA

Funciona em Claude Code, Codex, Antigravity, Hermes e outros harnesses (a receita pergunta onde instalar em cada um). Cole no chat:

```text
Leia o documento abaixo e siga o que está nele, fase por fase, na ordem:
https://raw.githubusercontent.com/RafaelMKn/skills-library/main/05-dev-harness-cli/akmon/references/adaptar-ao-usuario.md

(Se o repositório Akmon-skills já estiver clonado nesta máquina, leia o arquivo local:
05-dev-harness-cli/akmon/references/adaptar-ao-usuario.md.)

Resumo do que você vai fazer: me entrevistar, uma pergunta por vez, para entender como eu trabalho;
propor quais skills da biblioteca fazem sentido para mim; perguntar onde instalar (.claude, .agents
ou outro); perguntar se quero o akmon rodando em toda requisição; e podar o akmon para citar só o
que eu instalei. Não instale nem edite nenhum arquivo sem a minha permissão explícita.
Se não conseguir abrir o link, me peça para colar o conteúdo do arquivo.
```

A receita completa está em [`adaptar-ao-usuario.md`](05-dev-harness-cli/akmon/references/adaptar-ao-usuario.md).


## Bancadas da oficina (categorias)

### [Automação de Processos & n8n / Make](01-automacao-n8n-make/README.md) (`01-automacao-n8n-make/`) — 23 skills

Skills especializadas em orquestração, arquitetura de workflows, depuração, nós de código, validação de expressões e self-hosting em n8n e Make.

| Skill | Resumo |
|---|---|
| **[`make-manager`](01-automacao-n8n-make/make-manager/SKILL.md)** | Use esta skill para consultar, criar, editar, ativar, desativar, executar, exportar blueprint ou investigar logs de cená... |
| **[`n8n-agents`](01-automacao-n8n-make/n8n-agents/SKILL.md)** | Design n8n AI agents the right way. Use when building or editing any @n8n/n8n-nodes-langchain.* AI node — an AI Agent, L... |
| **[`n8n-binary-and-data`](01-automacao-n8n-make/n8n-binary-and-data/SKILL.md)** | Handle files and binary data in n8n correctly. Use when working with files, images, PDFs, attachments, uploads or downlo... |
| **[`n8n-code-javascript`](01-automacao-n8n-make/n8n-code-javascript/SKILL.md)** | Write JavaScript code in n8n Code nodes. Use when writing JavaScript in n8n, using $input/$json/$node syntax, making HTT... |
| **[`n8n-code-python`](01-automacao-n8n-make/n8n-code-python/SKILL.md)** | Write Python code in n8n Code nodes. Use when writing Python in n8n, using _input/_json/_node syntax, working with stand... |
| **[`n8n-code-tool`](01-automacao-n8n-make/n8n-code-tool/SKILL.md)** | Write JavaScript or Python for the n8n Custom Code Tool (@n8n/n8n-nodes-langchain.toolCode), the AI-agent-callable tool ... |
| **[`n8n-correcao-producao`](01-automacao-n8n-make/n8n-correcao-producao/SKILL.md)** | Use when changing, auditing, or extending an n8n flow in production. |
| **[`n8n-error-handling`](01-automacao-n8n-make/n8n-error-handling/SKILL.md)** | Wire n8n error handling so failures are loud, structured, and recoverable. Use when building any webhook/API workflow, a... |
| **[`n8n-expression-syntax`](01-automacao-n8n-make/n8n-expression-syntax/SKILL.md)** | Validate n8n expression syntax and fix common errors. Use when writing n8n expressions, using {{}} syntax, accessing $js... |
| **[`n8n-flow-builder`](01-automacao-n8n-make/n8n-flow-builder/SKILL.md)** | Protocolo de construção de fluxos n8n do zero ao ativo. Use sempre que for criar um workflow novo ou fazer uma alteração... |
| **[`n8n-flow-debugger`](01-automacao-n8n-make/n8n-flow-debugger/SKILL.md)** | Protocolo de diagnóstico de fluxos n8n que falham ou se comportam errado em execução. Use quando houver execução com err... |
| **[`n8n-flow-reviewer`](01-automacao-n8n-make/n8n-flow-reviewer/SKILL.md)** | Protocolo de revisão read-only de um fluxo n8n (JSON local ou workflow na instância). Use quando pedirem para revisar, v... |
| **[`n8n-manager`](01-automacao-n8n-make/n8n-manager/SKILL.md)** | Use esta skill quando precisar criar, editar, listar, recuperar, excluir, ativar/desativar fluxos ou inspecionar execuçõ... |
| **[`n8n-mcp-tools-expert`](01-automacao-n8n-make/n8n-mcp-tools-expert/SKILL.md)** | Expert guide for using n8n-mcp MCP tools effectively. Use when searching for nodes, validating configurations, accessing... |
| **[`n8n-multi-instance`](01-automacao-n8n-make/n8n-multi-instance/SKILL.md)** | Use when an n8n-mcp account targets more than one n8n instance — i.e. the `n8n_instances` tool is available, the user me... |
| **[`n8n-node-configuration`](01-automacao-n8n-make/n8n-node-configuration/SKILL.md)** | Operation-aware node configuration guidance. Use when configuring nodes, understanding property dependencies, determinin... |
| **[`n8n-self-hosting`](01-automacao-n8n-make/n8n-self-hosting/SKILL.md)** | Deploy a production self-hosted n8n end-to-end to a fresh Linux VM over SSH, using Docker Compose behind a Caddy reverse... |
| **[`n8n-servidor-vps`](01-automacao-n8n-make/n8n-servidor-vps/SKILL.md)** | Use when upgrading or recovering a self-hosted n8n VPS. |
| **[`n8n-subworkflows`](01-automacao-n8n-make/n8n-subworkflows/SKILL.md)** | Build reusable, composable n8n sub-workflows. Use when extracting shared logic, building anything multi-step or reused a... |
| **[`n8n-validation-expert`](01-automacao-n8n-make/n8n-validation-expert/SKILL.md)** | Interpret validation errors and guide fixing them. Use when encountering validation errors, validation warnings, false p... |
| **[`n8n-workflow-patterns`](01-automacao-n8n-make/n8n-workflow-patterns/SKILL.md)** | Proven workflow architectural patterns from real n8n workflows. Use when building new workflows, designing workflow stru... |
| **[`radar-n8n`](01-automacao-n8n-make/radar-n8n/SKILL.md)** | Varre as instancias n8n e reporta erros por causa raiz. |
| **[`using-n8n-mcp-skills`](01-automacao-n8n-make/using-n8n-mcp-skills/SKILL.md)** | Entry point for building, editing, validating, testing, or debugging n8n workflows through n8n-mcp. Use before any n8n w... |

### [Design, UI, Motion, 3D & Vídeo](02-design-ui-motion-3d/README.md) (`02-design-ui-motion-3d/`) — 34 skills

Skills para interfaces web de alto padrão, design systems, animações (GSAP, Framer Motion, Lottie), 3D (Three.js/R3F), vídeos programáticos (Remotion, Manim, ASCII), decks HTML e relatórios visuais.

| Skill | Resumo |
|---|---|
| **[`ad-creative`](02-design-ui-motion-3d/ad-creative/SKILL.md)** | Generate, iterate, and scale paid ad creative — hooks, headlines, descriptions, primary text, static image briefs, vi... |
| **[`animated-component-libraries`](02-design-ui-motion-3d/animated-component-libraries/SKILL.md)** | Pre-built animated React component collections combining Magic UI (150+ TypeScript/Tailwind/Motion components) and Re... |
| **[`architecture-diagram`](02-design-ui-motion-3d/architecture-diagram/SKILL.md)** | Dark-themed SVG architecture/cloud/infra diagrams as HTML. |
| **[`ascii-video`](02-design-ui-motion-3d/ascii-video/SKILL.md)** | ASCII video: convert video/audio to colored ASCII MP4/GIF. |
| **[`baoyu-infographic`](02-design-ui-motion-3d/baoyu-infographic/SKILL.md)** | Infographics: 21 layouts x 21 styles (信息图, 可视化). |
| **[`canvas`](02-design-ui-motion-3d/canvas/SKILL.md)** | A Codex Canvas is a live React app that the user can open beside the chat. You MUST use a canvas when the agent produ... |
| **[`claude-design`](02-design-ui-motion-3d/claude-design/SKILL.md)** | Design one-off HTML artifacts (landing, deck, prototype). |
| **[`design-dna`](02-design-ui-motion-3d/design-dna/SKILL.md)** | Extract, define, and apply design DNA across three dimensions: design system (tokens), design style (qualitative feel... |
| **[`design-md`](02-design-ui-motion-3d/design-md/SKILL.md)** | Author/validate/export Google's DESIGN.md token spec files. |
| **[`design-system-extraction`](02-design-ui-motion-3d/design-system-extraction/SKILL.md)** | Use ao extrair design system de site ou app de referência. Gera design-system.html único que vira fonte obrigatória d... |
| **[`editorial-html-content`](02-design-ui-motion-3d/editorial-html-content/SKILL.md)** | Use para portais HTML e exportação de reportagens. |
| **[`elevenlabs-motion`](02-design-ui-motion-3d/elevenlabs-motion/SKILL.md)** | Gera locuções pela API da ElevenLabs e entrega áudio com timings para sincronizar Reels, Shorts e vídeos em motion. U... |
| **[`frontend-slides`](02-design-ui-motion-3d/frontend-slides/SKILL.md)** | Cria apresentações HTML 16:9 com animações, 34 templates visuais e estágio fixo, ou converte arquivos PPT/PPTX para w... |
| **[`gsap-scrolltrigger`](02-design-ui-motion-3d/gsap-scrolltrigger/SKILL.md)** | Comprehensive skill for GSAP (GreenSock Animation Platform) and ScrollTrigger plugin. Use this skill when creating we... |
| **[`lightweight-3d-effects`](02-design-ui-motion-3d/lightweight-3d-effects/SKILL.md)** | Lightweight 3D effects for decorative elements and micro-interactions using Zdog, Vanta.js, and Vanilla-Tilt.js. Use... |
| **[`lottie-animations`](02-design-ui-motion-3d/lottie-animations/SKILL.md)** | After Effects animation rendering for web and React applications. Use this skill when implementing Lottie animations,... |
| **[`manim-video`](02-design-ui-motion-3d/manim-video/SKILL.md)** | Manim CE animations: 3Blue1Brown math/algo videos. |
| **[`modern-web-design`](02-design-ui-motion-3d/modern-web-design/SKILL.md)** | Modern web design trends, principles, and implementation patterns for 2024-2025. Use this skill when designing websit... |
| **[`motion-flux`](02-design-ui-motion-3d/motion-flux/SKILL.md)** | Conduz o pipeline editorial de vídeos em motion (Reels, Shorts, TikTok e anúncios verticais) — da pesquisa de referên... |
| **[`motion-framer`](02-design-ui-motion-3d/motion-framer/SKILL.md)** | Modern animation library for React and JavaScript. Create smooth, production-ready animations with motion components,... |
| **[`motionmaxxing`](02-design-ui-motion-3d/motionmaxxing/SKILL.md)** | Direct and build professional motion-graphics films (launch videos, product promos, feature reveals, brand stings, ki... |
| **[`naming`](02-design-ui-motion-3d/naming/SKILL.md)** | Name products, SaaS, brands, open source projects, bots, and apps. Use when the user needs to name something, find a... |
| **[`p5js`](02-design-ui-motion-3d/p5js/SKILL.md)** | p5.js sketches: gen art, shaders, interactive, 3D. |
| **[`popular-web-designs`](02-design-ui-motion-3d/popular-web-designs/SKILL.md)** | 54 real design systems (Stripe, Linear, Vercel) as HTML/CSS. |
| **[`product-visual-exploration`](02-design-ui-motion-3d/product-visual-exploration/SKILL.md)** | Use when exploring physical-product designs and mockups. |
| **[`react-spring-physics`](02-design-ui-motion-3d/react-spring-physics/SKILL.md)** | Physics-based animation library combining React Spring (spring dynamics, gesture integration, 60fps animations) and P... |
| **[`react-three-fiber`](02-design-ui-motion-3d/react-three-fiber/SKILL.md)** | Build declarative 3D scenes with React Three Fiber (R3F) - a React renderer for Three.js. Use when building interacti... |
| **[`redesign-landing-page`](02-design-ui-motion-3d/redesign-landing-page/SKILL.md)** | Use when redesigning a landing page or site brand. |
| **[`remotion-video`](02-design-ui-motion-3d/remotion-video/SKILL.md)** | Use when you need to render an actual video file with Remotion — React compositions, the Composition/Sequence/Transit... |
| **[`scroll-reveal-libraries`](02-design-ui-motion-3d/scroll-reveal-libraries/SKILL.md)** | Simple scroll-triggered reveal animations using AOS (Animate On Scroll). Use this skill when building marketing pages... |
| **[`songwriting-and-ai-music`](02-design-ui-motion-3d/songwriting-and-ai-music/SKILL.md)** | Songwriting craft and Suno AI music prompts. |
| **[`threejs-webgl`](02-design-ui-motion-3d/threejs-webgl/SKILL.md)** | Comprehensive skill for Three.js 3D web development. Use this skill when building interactive 3D scenes, WebGL/WebGPU... |
| **[`vitrine`](02-design-ui-motion-3d/vitrine/SKILL.md)** | Transforma dados de métricas em relatório/dashboard HTML autossuficiente e interativo com marca própria, pronto para... |
| **[`web3d-integration-patterns`](02-design-ui-motion-3d/web3d-integration-patterns/SKILL.md)** | Meta-skill for combining Three.js, GSAP ScrollTrigger, React Three Fiber, Motion, and React Spring for complex 3D web... |

### [Agentes Autônomos & Engenharia de Prompt](03-agentes-ia-prompts/README.md) (`03-agentes-ia-prompts/`) — 10 skills

Skills para construção, benchmark (eval sets) e calibração de agentes inteligentes em OpenClaw/Paperclip, engenharia de prompt avançada, computer use e humanização de copy.

| Skill | Resumo |
|---|---|
| **[`auditoria-trabalho-de-agente`](03-agentes-ia-prompts/auditoria-trabalho-de-agente/SKILL.md)** | Use ao conferir o que outro agente de IA fez. |
| **[`computer-use`](03-agentes-ia-prompts/computer-use/SKILL.md)** | Drive the desktop background-first; escalate on signal. |
| **[`create-subagent`](03-agentes-ia-prompts/create-subagent/SKILL.md)** | Create custom subagents for specialized AI tasks. Use when you want to create a new type of subagent, set up task-specif... |
| **[`esquadrao-agentes`](03-agentes-ia-prompts/esquadrao-agentes/SKILL.md)** | Briefings e contratos de subagentes para equipes multiagente autônomas. |
| **[`eval-set-agentes`](03-agentes-ia-prompts/eval-set-agentes/SKILL.md)** | Use ao medir se uma mudança em agente de IA melhorou ou piorou. Monta eval set versionado, roda contra o agente e compar... |
| **[`generative_ui`](03-agentes-ia-prompts/generative_ui/SKILL.md)** | How to render rich interactive HTML widgets inline in the chat or as standalone artifacts. Use this skill when you want ... |
| **[`ghl-prompt-flows`](03-agentes-ia-prompts/ghl-prompt-flows/SKILL.md)** | Use ao criar ou analisar prompts e fluxos de IA no GHL. |
| **[`humanizer`](03-agentes-ia-prompts/humanizer/SKILL.md)** | Humanize text: strip AI-isms, add voice. EN + PT-BR. |
| **[`openclaw-agent-creator`](03-agentes-ia-prompts/openclaw-agent-creator/SKILL.md)** | Expert guide for designing and building OpenClaw agents. Use this skill when asked to create, configure, or optimize an ... |
| **[`prompt-engineering-agentes`](03-agentes-ia-prompts/prompt-engineering-agentes/SKILL.md)** | Técnicas de engenharia de prompt para agentes autônomos em OpenClaw, Paperclip e n8n. Use ao escrever ou revisar o syste... |

### [APIs, Backend & Banco de Dados](04-backend-apis-banco/README.md) (`04-backend-apis-banco/`) — 14 skills

Skills para desenvolvimento de APIs com Fastify, ORM com Prisma, segurança OAuth 2.0/2.1, integrações com ClickUp, Airtable, Notion e Composio.

| Skill | Resumo |
|---|---|
| **[`airtable`](04-backend-apis-banco/airtable/SKILL.md)** | Airtable REST API via curl. Records CRUD, filters, upserts. |
| **[`clickup-api`](04-backend-apis-banco/clickup-api/SKILL.md)** | Chame a API REST v2/v3 do ClickUp diretamente para consultar, criar, atualizar ou gerenciar workspaces, spaces, folders,... |
| **[`composio`](04-backend-apis-banco/composio/SKILL.md)** | Route and complete Composio work across Composio For You and Composio Platform. Use when the user mentions Composio; wan... |
| **[`composio-apps`](04-backend-apis-banco/composio-apps/SKILL.md)** | Use when a task needs a real app account. Composio CLI. |
| **[`evolution-podman-local`](04-backend-apis-banco/evolution-podman-local/SKILL.md)** | Use when installing local Evolution API with Podman. |
| **[`fastify-best-practices`](04-backend-apis-banco/fastify-best-practices/SKILL.md)** | Guides development of Fastify Node.js backend servers and REST APIs using TypeScript or JavaScript. Use when building, c... |
| **[`integracao-api-terceiros`](04-backend-apis-banco/integracao-api-terceiros/SKILL.md)** | Use when integrating a client's CRM/ERP API. |
| **[`notion`](04-backend-apis-banco/notion/SKILL.md)** | Notion API + ntn CLI: pages, databases, markdown, Workers. |
| **[`oauth`](04-backend-apis-banco/oauth/SKILL.md)** | Implements OAuth 2.0/2.1 authorization flows in Fastify applications — configures authorization code with PKCE, client c... |
| **[`pg-budget-reservation-ledger`](04-backend-apis-banco/pg-budget-reservation-ledger/SKILL.md)** | Use when implementing PostgreSQL daily API budget gates. |
| **[`postgres-least-privilege-api-tests`](04-backend-apis-banco/postgres-least-privilege-api-tests/SKILL.md)** | Use when testing Postgres privilege and lock boundaries. |
| **[`prisma-cli`](04-backend-apis-banco/prisma-cli/SKILL.md)** | Prisma ORM CLI commands reference covering init, generate, migrate, db, dev, complete, studio, validate, format, debug, ... |
| **[`prisma-client-api`](04-backend-apis-banco/prisma-client-api/SKILL.md)** | Prisma Client API reference covering model queries, filters, operators, and client methods. Use when writing database qu... |
| **[`supabase-sql-permission-probes`](04-backend-apis-banco/supabase-sql-permission-probes/SKILL.md)** | Use when checking Supabase SQL permissions and ACLs. |

### [Ferramental de Desenvolvimento, CLI & Harness](05-dev-harness-cli/README.md) (`05-dev-harness-cli/`) — 64 skills

Skills para engenharia de software (TDD, debugging sistemático, code review, spike), gestão de PRs/GitHub, orquestração de harnesses (Claude Code, Codex, OpenCode, Hermes) e infraestrutura.

| Skill | Resumo |
|---|---|
| **[`agent-session-handoff`](05-dev-harness-cli/agent-session-handoff/SKILL.md)** | Use when forwarding instructions to a live agent session. |
| **[`antigravity-personalizacao`](05-dev-harness-cli/antigravity-personalizacao/SKILL.md)** | Orienta e cria customizações do agente Antigravity (regras, skills, plugins, hooks e servidores MCP), indicando onde cad... |
| **[`antigravity-referencia`](05-dev-harness-cli/antigravity-referencia/SKILL.md)** | Responde dúvidas de uso do Antigravity (CLI agy, IDE, aplicativo 2.0 e SDK Python) combinando um mapa offline com a docu... |
| **[`auditoria-infra-hospedagem`](05-dev-harness-cli/auditoria-infra-hospedagem/SKILL.md)** | Use when auditing a hosting account: cost, waste, DNS. |
| **[`babysit`](05-dev-harness-cli/babysit/SKILL.md)** | Keep a PR merge-ready by triaging comments, resolving clear conflicts, and fixing CI in a loop. |
| **[`blocked-page-recovery`](05-dev-harness-cli/blocked-page-recovery/SKILL.md)** | Use when a fetch fails: 403/429, paywall, WAF, bot wall. |
| **[`chromium-print-regression`](05-dev-harness-cli/chromium-print-regression/SKILL.md)** | Use when testing CSS print with real Chromium PDFs. |
| **[`claude-code`](05-dev-harness-cli/claude-code/SKILL.md)** | Delegate coding to Claude Code CLI (features, PRs). |
| **[`codebase-inspection`](05-dev-harness-cli/codebase-inspection/SKILL.md)** | Inspect codebases w/ pygount: LOC, languages, ratios. |
| **[`codex`](05-dev-harness-cli/codex/SKILL.md)** | Delegate coding to OpenAI Codex CLI (features, PRs). |
| **[`cursor-hooks`](05-dev-harness-cli/cursor-hooks/SKILL.md)** | Cria e edita hooks do Cursor (hooks.json mais scripts ou verificações em prompt) que auditam, bloqueiam, reescrevem entr... |
| **[`cursor-rules`](05-dev-harness-cli/cursor-rules/SKILL.md)** | Cria regras persistentes do Cursor em arquivos .mdc dentro de .cursor/rules/, escolhendo entre regra sempre ativa, por t... |
| **[`cursor-skill-authoring`](05-dev-harness-cli/cursor-skill-authoring/SKILL.md)** | Guia a criação de skills de agente para o Cursor (pasta com SKILL.md, frontmatter, descrição, corpo e arquivos de apoio)... |
| **[`delegated-cli-runtime`](05-dev-harness-cli/delegated-cli-runtime/SKILL.md)** | Use when integrating a structured external agent CLI. |
| **[`dogfood`](05-dev-harness-cli/dogfood/SKILL.md)** | Exploratory QA of web apps: find bugs, evidence, reports. |
| **[`doit`](05-dev-harness-cli/doit/SKILL.md)** | Use when told /doit: implement approved doc via subagents. |
| **[`domain-modeling`](05-dev-harness-cli/domain-modeling/SKILL.md)** | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a CONTEXT.md, o... |
| **[`akmon`](05-dev-harness-cli/akmon/SKILL.md)** | Use em toda requisição de trabalho (skill padrão editável). Escolhe e roda a skill ideal. |
| **[`external-agent-runtime-integration`](05-dev-harness-cli/external-agent-runtime-integration/SKILL.md)** | Use when integrating an external agent CLI runtime. |
| **[`github`](05-dev-harness-cli/github/SKILL.md)** | GitHub via gh CLI: PRs, issues, reviews, repos, auth. |
| **[`grill-with-docs`](05-dev-harness-cli/grill-with-docs/SKILL.md)** | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. |
| **[`grilling`](05-dev-harness-cli/grilling/SKILL.md)** | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or u... |
| **[`guia-contexto-projeto`](05-dev-harness-cli/guia-contexto-projeto/SKILL.md)** | Use ao fazer guia de contexto, spec técnica ou tasks de v1. |
| **[`hermes-agent`](05-dev-harness-cli/hermes-agent/SKILL.md)** | Use, configure, theme, extend, and orchestrate Hermes Agent. |
| **[`hermes-agent-skill-authoring`](05-dev-harness-cli/hermes-agent-skill-authoring/SKILL.md)** | Author in-repo SKILL.md files: frontmatter and structure. |
| **[`hermes-context-tuning`](05-dev-harness-cli/hermes-context-tuning/SKILL.md)** | Use when Hermes is slow, costly, or context-heavy. |
| **[`hermes-roteamento-modelos`](05-dev-harness-cli/hermes-roteamento-modelos/SKILL.md)** | Use when changing Hermes models, effort or fallback. |
| **[`hermes-voz`](05-dev-harness-cli/hermes-voz/SKILL.md)** | Use when setting up or debugging Hermes voice and wake. |
| **[`ia-quota-monitor`](05-dev-harness-cli/ia-quota-monitor/SKILL.md)** | Monitor, consultar e gerenciar cotas e limites de taxa de IA (Claude Code, OpenAI Codex e Google Antigravity/Gemini) no ... |
| **[`impeccable`](05-dev-harness-cli/impeccable/SKILL.md)** | Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, ... |
| **[`incident-forensics`](05-dev-harness-cli/incident-forensics/SKILL.md)** | Reconstrói quando, como e o tamanho real de um incidente. |
| **[`infra-vps-producao`](05-dev-harness-cli/infra-vps-producao/SKILL.md)** | Use when operating a production VPS: Docker, Traefik, DNS. |
| **[`inspecting-hermes-desktop-dom`](05-dev-harness-cli/inspecting-hermes-desktop-dom/SKILL.md)** | Read the live Hermes desktop DOM/CSS over CDP. |
| **[`last30days-skill`](05-dev-harness-cli/last30days-skill/skills/last30days/SKILL.md)** | Research what people actually say about any topic in the last 30 days. Pulls posts and engagement from Reddit, X, YouTub... |
| **[`limpeza-workspace-dev`](05-dev-harness-cli/limpeza-workspace-dev/SKILL.md)** | Use ao limpar pasta dev: worktrees, backups, clones. |
| **[`linux-app-management`](05-dev-harness-cli/linux-app-management/SKILL.md)** | Use ao gerenciar apps e backups no Linux. |
| **[`linux-audio-pipewire`](05-dev-harness-cli/linux-audio-pipewire/SKILL.md)** | Corrige áudio no Linux — PipeWire, mic, Bluetooth, ganho. |
| **[`linux-desktop-customization`](05-dev-harness-cli/linux-desktop-customization/SKILL.md)** | Use when customizing Linux desktop themes and panels. |
| **[`linux-memory-swap-tuning`](05-dev-harness-cli/linux-memory-swap-tuning/SKILL.md)** | Use when tuning Linux swap, zram, zswap or memory pressure. |
| **[`linux-power-management`](05-dev-harness-cli/linux-power-management/SKILL.md)** | Use when diagnosing Linux power, heat, fan, or CPU. |
| **[`loop`](05-dev-harness-cli/loop/SKILL.md)** | Run a prompt or skill on a recurring local interval using monitored background shell output. Use for /loop, polling stat... |
| **[`maintaining-custom-forks`](05-dev-harness-cli/maintaining-custom-forks/SKILL.md)** | Use when maintaining a production fork with custom code. |
| **[`cursor-migracao-para-skills`](05-dev-harness-cli/cursor-migracao-para-skills/SKILL.md)** | Converte regras do Cursor aplicadas pelo agente (.mdc sem globs e sem alwaysApply) e comandos de barra (.md) para skills... |
| **[`migrate-workflows`](05-dev-harness-cli/migrate-workflows/SKILL.md)** | Automatically migrate legacy workflows to modern skills across global and workspace configurations. Scans for existing w... |
| **[`node-inspect-debugger`](05-dev-harness-cli/node-inspect-debugger/SKILL.md)** | Debug Node.js via --inspect + Chrome DevTools Protocol CLI. |
| **[`opencode`](05-dev-harness-cli/opencode/SKILL.md)** | Delegate coding to OpenCode CLI (features, PR review). |
| **[`permissioned-github`](05-dev-harness-cli/permissioned-github/SKILL.md)** | Guidelines for interacting with GitHub and request permissions from the user when commands fail due to restrictions in t... |
| **[`previa-carregamento-regressao`](05-dev-harness-cli/previa-carregamento-regressao/SKILL.md)** | Use ao testar prévias de carregamento HTML e React. |
| **[`python-debugpy`](05-dev-harness-cli/python-debugpy/SKILL.md)** | Debug Python: pdb REPL + debugpy remote (DAP). |
| **[`qa-chrome`](05-dev-harness-cli/qa-chrome/SKILL.md)** | Use ao testar PRs com navegador e provas auditáveis. |
| **[`requesting-code-review`](05-dev-harness-cli/requesting-code-review/SKILL.md)** | Pre-commit review: security scan, quality gates, auto-fix. |
| **[`cursor-sdk-guia`](05-dev-harness-cli/cursor-sdk-guia/SKILL.md)** | Orienta integrações com o SDK TypeScript do Cursor (@cursor/sdk) para rodar agentes em scripts, CI, ações do GitHub, ser... |
| **[`sdlc-review`](05-dev-harness-cli/sdlc-review/SKILL.md)** | Review Kanban handoffs and route verified outcomes. |
| **[`shell`](05-dev-harness-cli/shell/SKILL.md)** | Runs the rest of a /shell request as a literal shell command. Use only when the user explicitly invokes /shell and wants... |
| **[`simplify-code`](05-dev-harness-cli/simplify-code/SKILL.md)** | Parallel 4-agent cleanup of recent code changes. |
| **[`skill-scout`](05-dev-harness-cli/skill-scout/SKILL.md)** | Procura, instala e gerencia skills de agente: pesquisa num índice local de fontes e, sob demanda, no GitHub e na web, e ... |
| **[`spike`](05-dev-harness-cli/spike/SKILL.md)** | Throwaway experiments to validate an idea before build. |
| **[`split-to-prs`](05-dev-harness-cli/split-to-prs/SKILL.md)** | Split current work into small reviewable PRs. Use when the user asks to split a chat, set of changes, branch, or PR. |
| **[`cursor-cli-statusline`](05-dev-harness-cli/cursor-cli-statusline/SKILL.md)** | Configura uma linha de status personalizada acima do prompt da CLI do Cursor (statusLine em cli-config.json, com script ... |
| **[`storage-timeout-profiling`](05-dev-harness-cli/storage-timeout-profiling/SKILL.md)** | Use when storage-heavy tests time out. |
| **[`systematic-debugging`](05-dev-harness-cli/systematic-debugging/SKILL.md)** | 4-phase root cause debugging: understand bugs before fixing. |
| **[`test-driven-development`](05-dev-harness-cli/test-driven-development/SKILL.md)** | TDD: enforce RED-GREEN-REFACTOR, tests before code. |
| **[`cursor-cli-config`](05-dev-harness-cli/cursor-cli-config/SKILL.md)** | Consulta e altera as preferências da CLI do Cursor em ~/.cursor/cli-config.json (permissões, modo de aprovação, vim, exi... |
| **[`cursor-editor-settings`](05-dev-harness-cli/cursor-editor-settings/SKILL.md)** | Altera as configurações do usuário do editor Cursor (settings.json do perfil de usuário), preservando o resto do arquivo... |

### [Produtividade, Pesquisa, Documentos & Mídia](06-produtividade-pesquisa-docs/README.md) (`06-produtividade-pesquisa-docs/`) — 40 skills

Skills para automação de escritório (Word, Excel, PDF, PowerPoint), análise determinística de planilhas, estudo com revisão espaçada, conformidade/auditoria, Google Workspace, PKM (Obsidian), pesquisa acadêmica e mídia.

| Skill | Resumo |
|---|---|
| **[`alambique`](06-produtividade-pesquisa-docs/alambique/SKILL.md)** | Destilador de conteúdo e estudo com revisão espaçada (SM-2) em PT-BR. Use para resumir vídeos, aulas, podcasts ou art... |
| **[`apple-notes`](06-produtividade-pesquisa-docs/apple-notes/SKILL.md)** | Manage Apple Notes via memo CLI: create, search, edit. |
| **[`apple-reminders`](06-produtividade-pesquisa-docs/apple-reminders/SKILL.md)** | Apple Reminders via remindctl: add, list, complete. |
| **[`arxiv`](06-produtividade-pesquisa-docs/arxiv/SKILL.md)** | Search arXiv papers by keyword, author, category, or ID. |
| **[`box`](06-produtividade-pesquisa-docs/box/SKILL.md)** | Box manages cloud files, sharing, search, and metadata. |
| **[`carreira-e-posicionamento`](06-produtividade-pesquisa-docs/carreira-e-posicionamento/SKILL.md)** | Use ao revisar currículo para ATS, reescrever LinkedIn, montar plano de estudos ou roadmap de carreira em tecnologia. |
| **[`competitor-news-monitor`](06-produtividade-pesquisa-docs/competitor-news-monitor/SKILL.md)** | Watch named companies for material news; cited digests. |
| **[`curriculo-blindado`](06-produtividade-pesquisa-docs/curriculo-blindado/SKILL.md)** | Use ao submeter curriculo a banca de 7 avaliadores. |
| **[`document-to-action-items`](06-produtividade-pesquisa-docs/document-to-action-items/SKILL.md)** | Extract cited obligations, deadlines, tasks from documents. |
| **[`documentos-dados-publicos`](06-produtividade-pesquisa-docs/documentos-dados-publicos/SKILL.md)** | Use ao coletar documentos e bases oficiais em lote. |
| **[`docx`](06-produtividade-pesquisa-docs/docx/SKILL.md)** | Create, read, edit, template, and review Word .docx files. |
| **[`email-inbox-triage`](06-produtividade-pesquisa-docs/email-inbox-triage/SKILL.md)** | Triage an inbox: prioritize threads, draft replies safely. |
| **[`esquadro`](06-produtividade-pesquisa-docs/esquadro/SKILL.md)** | Auditor de conformidade e qualidade em PT-BR (LGPD, ISO 9001/27001, NRs e fiscalizações). Use para montar checklists... |
| **[`findmy`](06-produtividade-pesquisa-docs/findmy/SKILL.md)** | Track Apple devices/AirTags via FindMy.app on macOS. |
| **[`garimpo`](06-produtividade-pesquisa-docs/garimpo/SKILL.md)** | Analista determinístico de planilhas e CSVs em PT-BR usando Python puro. Use para perfilar colunas, agrupar, filtrar,... |
| **[`gif-search`](06-produtividade-pesquisa-docs/gif-search/SKILL.md)** | Search/download GIFs from Tenor via curl + jq. |
| **[`google-workspace`](06-produtividade-pesquisa-docs/google-workspace/SKILL.md)** | Gmail, Calendar, Drive, Docs, Sheets via gws CLI or Python. |
| **[`grounded-citations`](06-produtividade-pesquisa-docs/grounded-citations/SKILL.md)** | Ground answers and documents in cited, verifiable sources. |
| **[`himalaya`](06-produtividade-pesquisa-docs/himalaya/SKILL.md)** | Himalaya CLI: IMAP/SMTP email from terminal. |
| **[`imessage`](06-produtividade-pesquisa-docs/imessage/SKILL.md)** | Send and receive iMessages/SMS via the imsg CLI on macOS. |
| **[`llm-wiki`](06-produtividade-pesquisa-docs/llm-wiki/SKILL.md)** | Karpathy's LLM Wiki: build/query interlinked markdown KB. |
| **[`maps`](06-produtividade-pesquisa-docs/maps/SKILL.md)** | Geocode, POIs, routes, timezones via OpenStreetMap/OSRM. |
| **[`meeting-action-items`](06-produtividade-pesquisa-docs/meeting-action-items/SKILL.md)** | Turn meeting notes into cited decisions, owners, tickets. |
| **[`notion-publico-raspagem`](06-produtividade-pesquisa-docs/notion-publico-raspagem/SKILL.md)** | Use ao raspar página pública do Notion sem login. |
| **[`notion-reestruturacao-workspace`](06-produtividade-pesquisa-docs/notion-reestruturacao-workspace/SKILL.md)** | Use when restructuring a Notion workspace safely. |
| **[`notion-view-presentation`](06-produtividade-pesquisa-docs/notion-view-presentation/SKILL.md)** | Use when slimming Notion tables without changing data. |
| **[`obsidian`](06-produtividade-pesquisa-docs/obsidian/SKILL.md)** | Read, search, create, and edit notes in the Obsidian vault. |
| **[`pauta-definicao-cliente`](06-produtividade-pesquisa-docs/pauta-definicao-cliente/SKILL.md)** | Monta pauta de reunião para destravar decisão de cliente. |
| **[`pdf`](06-produtividade-pesquisa-docs/pdf/SKILL.md)** | PDF files: create, read, merge, fill, OCR, edit text. |
| **[`powerpoint`](06-produtividade-pesquisa-docs/powerpoint/SKILL.md)** | Create, read, edit .pptx decks with python-pptx. |
| **[`product-price-monitor`](06-produtividade-pesquisa-docs/product-price-monitor/SKILL.md)** | Watch product, flight, or listing prices; alert on target. |
| **[`relatorio-resultados-cliente`](06-produtividade-pesquisa-docs/relatorio-resultados-cliente/SKILL.md)** | Use when building a client results/metrics report. |
| **[`shark-tank`](06-produtividade-pesquisa-docs/shark-tank/SKILL.md)** | Avalia e estressa uma ideia de negócio ou projeto como se fosse a banca do Shark Tank. Questiona premissas, destrinch... |
| **[`songsee`](06-produtividade-pesquisa-docs/songsee/SKILL.md)** | Audio spectrograms/features (mel, chroma, MFCC) via CLI. |
| **[`teams-meeting-pipeline`](06-produtividade-pesquisa-docs/teams-meeting-pipeline/SKILL.md)** | Teams meeting summaries, job replay, Graph subscriptions. |
| **[`weekly-review-planning`](06-produtividade-pesquisa-docs/weekly-review-planning/SKILL.md)** | Weekly reset: commitments, stalled work, next-week plan. |
| **[`whatsapp-baileys-local`](06-produtividade-pesquisa-docs/whatsapp-baileys-local/SKILL.md)** | Use when sending WhatsApp via the local Baileys bench. |
| **[`xlsx`](06-produtividade-pesquisa-docs/xlsx/SKILL.md)** | Create, read, edit Excel .xlsx workbooks and CSVs. |
| **[`xurl`](06-produtividade-pesquisa-docs/xurl/SKILL.md)** | X/Twitter via xurl CLI: raw post search, posting, DM, media. |
| **[`youtube-content`](06-produtividade-pesquisa-docs/youtube-content/SKILL.md)** | YouTube transcripts to summaries, threads, blogs. |

### [Negócios, Operações, Comercial & Financeiro](07-negocios-operacoes-comercial/README.md) (`07-negocios-operacoes-comercial/`) — 12 skills

Skills em PT-BR para operação de agências, consultorias e negócios de serviço: escopo de projetos de IA, precificação, onboarding, retenção/CS, financeiro (mini-CFO), recebíveis, fiscal BR, tráfego pago, e-mail marketing, posicionamento, negociação e prova social.

| Skill | Resumo |
|---|---|
| **[`ancora`](07-negocios-operacoes-comercial/ancora/SKILL.md)** | Retenção de clientes recorrentes e Customer Success em PT-BR. Use para acompanhar saúde da carteira (verde/amarelo/ve... |
| **[`aplauso`](07-negocios-operacoes-comercial/aplauso/SKILL.md)** | Motor de reputação, prova social e indicações em PT-BR. Use para pedir avaliações no momento certo, catalogar depoime... |
| **[`baliza`](07-negocios-operacoes-comercial/baliza/SKILL.md)** | Posicionamento e diferenciação competitiva em PT-BR. Use para mapear concorrentes, encontrar espaços vazios de mercad... |
| **[`cais`](07-negocios-operacoes-comercial/cais/SKILL.md)** | Onboarding e intake de cliente novo em PT-BR. Use após fechar uma venda para dar boas-vindas, rodar questionário de i... |
| **[`farol`](07-negocios-operacoes-comercial/farol/SKILL.md)** | Analista financeiro (mini-CFO) em PT-BR usando CSV local. Use para fechamento mensal, cálculo de sobra, margem por se... |
| **[`fiel`](07-negocios-operacoes-comercial/fiel/SKILL.md)** | Precificação estratégica em PT-BR para serviços e agências. Use para diagnosticar margem e ponto de equilíbrio, escol... |
| **[`fisco`](07-negocios-operacoes-comercial/fisco/SKILL.md)** | Organizador fiscal brasileiro em PT-BR. Use para manter calendário de obrigações (DAS, declarações, envio ao contador... |
| **[`missiva`](07-negocios-operacoes-comercial/missiva/SKILL.md)** | Sistema de e-mail marketing e newsletter em PT-BR. Use para higiene e segmentação de lista, sequências de ciclo de vi... |
| **[`planta`](07-negocios-operacoes-comercial/planta/SKILL.md)** | Escritório de projetos de automação e IA para agências e consultores em PT-BR. Use para levantar briefing, mapear pro... |
| **[`regua`](07-negocios-operacoes-comercial/regua/SKILL.md)** | Controle de recebíveis e régua de cobrança humanizada em PT-BR. Use para cadastrar valores a receber, acompanhar atra... |
| **[`tato`](07-negocios-operacoes-comercial/tato/SKILL.md)** | Co-piloto de conversas difíceis e negociação em PT-BR. Use para redigir ou responder mensagens delicadas, recusar ped... |
| **[`turbina`](07-negocios-operacoes-comercial/turbina/SKILL.md)** | Copiloto de tráfego pago (Meta Ads e Google Ads) em PT-BR. Use para estruturar campanhas, calcular verba e ROAS/CPA d... |

### [Segurança Ofensiva & AppSec (Autorizado)](08-seguranca-appsec/README.md) (`08-seguranca-appsec/`) — 22 skills

Metodologia AppSec e teste de segurança **exclusivamente em sistemas próprios ou com autorização por escrito e escopo definido** (Web, API, Auth, CI/CD e Cloud; sem evasão de WAF nem scripts executáveis).

| Skill | Resumo |
|---|---|
| **[`offensive-api-abuse`](08-seguranca-appsec/offensive-api-abuse/SKILL.md)** | Advanced API exploitation methodology focused on business logic abuse and sophisticated attack patterns that bypass t... |
| **[`offensive-api-security`](08-seguranca-appsec/offensive-api-security/SKILL.md)** | Comprehensive API security testing methodology covering REST, gRPC, and WebSocket attack surfaces. Addresses the full... |
| **[`offensive-business-logic`](08-seguranca-appsec/offensive-business-logic/SKILL.md)** | Business logic vulnerability testing for web/mobile/API engagements. Covers workflow bypass, state machine violations... |
| **[`offensive-cicd-pipeline`](08-seguranca-appsec/offensive-cicd-pipeline/SKILL.md)** | Comprehensive CI/CD pipeline exploitation methodology covering GitHub Actions injection vectors (expression injection... |
| **[`offensive-cicd-secrets`](08-seguranca-appsec/offensive-cicd-secrets/SKILL.md)** | Comprehensive secrets extraction methodology targeting CI/CD environments across all major platforms. Covers environm... |
| **[`offensive-cloud`](08-seguranca-appsec/offensive-cloud/SKILL.md)** | Cloud security attack methodology covering AWS, Azure, and GCP. Includes credential harvesting (IMDS, ~/.aws, env var... |
| **[`offensive-deserialization`](08-seguranca-appsec/offensive-deserialization/SKILL.md)** | Insecure deserialization exploitation across Java, PHP, .NET, Python, Node.js, and Ruby. Covers gadget chain construc... |
| **[`offensive-file-upload`](08-seguranca-appsec/offensive-file-upload/SKILL.md)** | File upload vulnerability checklist: MIME type bypass, extension bypass, magic byte manipulation, path traversal in f... |
| **[`offensive-graphql`](08-seguranca-appsec/offensive-graphql/SKILL.md)** | Offensive methodology for attacking GraphQL APIs during penetration tests and bug bounty engagements. Covers the full... |
| **[`offensive-idor`](08-seguranca-appsec/offensive-idor/SKILL.md)** | IDOR (Insecure Direct Object Reference) testing checklist: object ID enumeration, horizontal/vertical privilege escal... |
| **[`offensive-jwt`](08-seguranca-appsec/offensive-jwt/SKILL.md)** | JWT attack methodology for penetration testers. Covers algorithm confusion (alg:none, RS256→HS256), weak HMAC secret... |
| **[`offensive-oauth`](08-seguranca-appsec/offensive-oauth/SKILL.md)** | OAuth 2.0 attack checklist: authorization code interception, redirect_uri bypass, CSRF on OAuth flow, state parameter... |
| **[`offensive-open-redirect`](08-seguranca-appsec/offensive-open-redirect/SKILL.md)** | Open redirect vulnerability checklist: parameter identification, bypass techniques (URL encoding, double slashes, CRL... |
| **[`offensive-parameter-pollution`](08-seguranca-appsec/offensive-parameter-pollution/SKILL.md)** | HTTP parameter pollution (HPP) checklist: duplicate parameter injection, backend vs frontend parsing differences, WAF... |
| **[`offensive-race-condition`](08-seguranca-appsec/offensive-race-condition/SKILL.md)** | Race condition (TOCTOU) testing checklist: identifying timing windows, Burp Suite Turbo Intruder, Last-Byte sync tech... |
| **[`offensive-rce`](08-seguranca-appsec/offensive-rce/SKILL.md)** | Remote Code Execution testing checklist: OS command injection, SSTI-to-RCE, deserialization RCE, file upload RCE, XXE... |
| **[`offensive-request-smuggling`](08-seguranca-appsec/offensive-request-smuggling/SKILL.md)** | HTTP request smuggling checklist: CL.TE, TE.CL, TE.TE variants, detection with timing and differential responses, WAF... |
| **[`offensive-sqli`](08-seguranca-appsec/offensive-sqli/SKILL.md)** | SQL injection testing skill for offensive security assessments and bug bounty hunting. Covers error-based, UNION-base... |
| **[`offensive-ssrf`](08-seguranca-appsec/offensive-ssrf/SKILL.md)** | Server-Side Request Forgery testing checklist: SSRF discovery, blind SSRF with out-of-band, cloud metadata endpoints... |
| **[`offensive-ssti`](08-seguranca-appsec/offensive-ssti/SKILL.md)** | Dense description covering Server-Side Template Injection across Jinja2, Twig, Freemarker, Velocity, Pebble, Smarty,... |
| **[`offensive-xss`](08-seguranca-appsec/offensive-xss/SKILL.md)** | Cross-Site Scripting testing checklist: stored/reflected/DOM/blind XSS discovery, polyglot payloads, CSP bypass, XSS... |
| **[`offensive-xxe`](08-seguranca-appsec/offensive-xxe/SKILL.md)** | XML External Entity injection testing checklist: classic XXE, blind XXE (out-of-band), XXE via file upload (SVG/docx)... |

## Como levar uma peça para a sua forja

### 1. Claude Code
Crie links simbólicos ou junctions para a pasta `.claude/skills/`:

```bash
# Exemplo no Linux/macOS:
ln -s "$(pwd)/01-automacao-n8n-make/n8n-flow-builder" ~/.claude/skills/n8n-flow-builder
```

### 2. Codex
Copie ou linke a pasta da skill para `~/.agents/skills/<skill>/` (todos os projetos) ou
`.agents/skills/<skill>/` na raiz do repositório (só aquele projeto).

### 3. Antigravity
Mesma pasta de projeto do Codex, `.agents/skills/<skill>/`; para valer em todos os projetos, use
`~/.gemini/config/skills/<skill>/` (a única pasta global que o app, a CLI e a IDE leem).

### 4. OpenClaw
Skills em `~/.agents/skills/<skill>/` (mesma pasta do Codex) ou `<workspace>/skills/<skill>/` para um
agente só.

### 5. Hermes
Skills em `~/.hermes/skills/<skill>/`, ou deixe o Hermes ler a pasta do Codex com
`hermes config set skills.external_dirs '["~/.agents/skills"]'`. Skills de projeto
(`.hermes/skills/` ou `.agents/skills/` na raiz do repo) só carregam depois de `hermes skills trust`.
O Hermes é onde a biblioteca rende mais (carregamento automático do `akmon`, subagentes,
orquestração).

Prefere não montar isso à mão? Use o prompt da seção do [`akmon`](#skill-padrão-editável-akmon): a sua
IA pergunta, escolhe e instala por você.

## Contribuindo

Correções e skills novas são bem-vindas. Leia o [CONTRIBUTING.md](CONTRIBUTING.md): skill nova começa por uma issue, e todo commit leva assinatura DCO (`git commit -s`). Dúvidas e ideias vão em [Discussions](https://github.com/RafaelMKn/Akmon-Skills/discussions); falhas de segurança, pelo canal privado descrito em [SECURITY.md](SECURITY.md). Como a triagem funciona: [MAINTAINERS.md](MAINTAINERS.md).

## Contribuidores

Quem tiver contribuição mergeada aparece aqui e no campo `author` da skill.

<!-- Adicionar em ordem de primeira contribuição: - [@usuario](https://github.com/usuario): skill ou contribuição -->

## Licença

Trabalho original sob [MIT](LICENSE) (Akmon contributors). Skills de terceiros mantêm a licença e o crédito originais: veja [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

---
*Akmon Skills — forjado em produção.*
