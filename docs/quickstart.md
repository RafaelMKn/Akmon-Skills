# Quickstart: try one skill with Codex

Use [`humanizer`](../03-agentes-ia-prompts/humanizer/SKILL.md) to rewrite a sample product update. This example installs the skill in a disposable Git project, not in your personal skills directory.

## 1. Check your prerequisites

Use a POSIX shell with Git and the [Codex CLI](https://developers.openai.com/codex/noninteractive). Check that `codex --version` runs and that `codex login status` reports a signed-in session. This example was tested with Codex CLI 0.170.0.

## 2. Copy and try the skill

The following block clones the library next to the demo project, copies the entire skill folder (including its license and references), and runs Codex in read-only mode:

```sh
(
  set -eu
  demo=$(mktemp -d)
  printf 'Demo directory: %s\n' "$demo"
  git clone --depth 1 https://github.com/RafaelMKn/Akmon-Skills.git "$demo/Akmon-Skills"
  mkdir "$demo/project"
  cd "$demo/project"
  git init -q
  mkdir -p .agents/skills
  cp -R "$demo/Akmon-Skills/03-agentes-ia-prompts/humanizer" .agents/skills/

  codex exec --ephemeral --ignore-user-config --ignore-rules \
    --disable hooks --disable plugins --disable apps \
    -c 'mcp_servers={}' -c 'web_search="disabled"' --sandbox read-only \
    'Use $humanizer to rewrite this product update in plain English: "We are thrilled to unveil a groundbreaking new search experience that makes it easier than ever to find saved reports." Return only the rewrite. Do not edit any files.'
)
```

Expect a shorter version that keeps the original meaning, such as “We've updated search to make it easier to find your saved reports.” The wording can vary.

If Codex doesn't see `$humanizer`, check that `.agents/skills/humanizer/SKILL.md` is inside the demo project and that you started Codex from that project's root. In an interactive Codex session, `/skills` lists available skills. If another `humanizer` is already installed for your user, check that you're selecting the copy from the demo project. See [how Codex finds skills](https://developers.openai.com/codex/skills#where-codex-loads-local-skills).

You can delete the printed demo directory when you're done. To try another skill, browse the [catalog](../README.pt-BR.md) and read the skill's requirements before copying it. For a guided setup that helps you select and route between skills, see the [Akmon onboarding guide (PT-BR)](../05-dev-harness-cli/akmon/references/adaptar-ao-usuario.md).
