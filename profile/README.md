# Agentrail

We build open-source tools for teams shipping with AI agents:

- **[Agentrail](https://www.agentrail.co/)** shows how AI agents use your product and where they get stuck — checking whether agents can read your docs, then following their steps from a quickstart page to a failed API request or MCP tool call. ([Quickstart](https://www.agentrail.co/docs/quickstart) · [Docs](https://www.agentrail.co/docs) · [API reference](https://www.agentrail.co/docs/api-reference/introduction))
- **[Software Factory](https://github.com/agentrail-co/software-factory)** runs coding agents in isolated sandboxes with zero write credentials, verifies every change with offline gates, and binds human approval to the exact commit you reviewed. ([Docs](https://github.com/agentrail-co/software-factory/blob/main/docs/README.md) · [Latest release](https://github.com/agentrail-co/software-factory/releases/tag/v0.2.1) · [Discord](https://discord.gg/sH6g2jAQk))

## Start contributing

Pick the repository that matches your stack, get the local tests running, and check open issues before starting a larger change.

| Repository | What it covers | Guide | Local setup | Issues |
| --- | --- | --- | --- | --- |
| [`agentrail`](https://github.com/agentrail-co/agentrail) | Open-core Agentrail platform, local `agentrail check` CLI, and GitHub Action (TypeScript / pnpm, Docker) | [Guide](https://github.com/agentrail-co/agentrail/blob/main/CONTRIBUTING.md) · [Self-hosting](https://github.com/agentrail-co/agentrail/blob/main/docs/self-hosting.md) | [Quickstart](https://github.com/agentrail-co/agentrail#quickstart) · [CLI](https://github.com/agentrail-co/agentrail/tree/main/cli) | [`good first issue`](https://github.com/agentrail-co/agentrail/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) |
| [`software-factory`](https://github.com/agentrail-co/software-factory) | Control plane, CLI, web UI, sandbox adapters, harness drivers, offline gates, domain packs (TypeScript / Bun + Node 24, Go) | [Guide](https://github.com/agentrail-co/software-factory/blob/main/CONTRIBUTING.md) · [Roadmap](https://github.com/agentrail-co/software-factory/blob/main/docs/roadmap.md) | [Quickstart](https://github.com/agentrail-co/software-factory#quickstart) · [Checks](https://github.com/agentrail-co/software-factory#contributing) | [`good first issue`](https://github.com/agentrail-co/software-factory/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) · [`help wanted`](https://github.com/agentrail-co/software-factory/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22) |
| [`agentrail-js`](https://github.com/agentrail-co/agentrail-js) | Edge, Browser, Node.js, CLI, and Core SDKs (TypeScript / pnpm) | [Guide](https://github.com/agentrail-co/agentrail-js/blob/main/CONTRIBUTING.md) | [Development](https://github.com/agentrail-co/agentrail-js/blob/main/CONTRIBUTING.md#development) | [Issues](https://github.com/agentrail-co/agentrail-js/issues) |
| [`agentrail-go`](https://github.com/agentrail-co/agentrail-go) | Go SDK for HTTP, MCP, and Actor Trust (Go) | [Guide](https://github.com/agentrail-co/agentrail-go/blob/main/CONTRIBUTING.md) | [Development](https://github.com/agentrail-co/agentrail-go/blob/main/CONTRIBUTING.md#development) | [Issues](https://github.com/agentrail-co/agentrail-go/issues) |
| [`agentrail-python`](https://github.com/agentrail-co/agentrail-python) | Python SDK for FastAPI, Django, Flask, ASGI/WSGI, and MCP (Python / uv) | [Guide](https://github.com/agentrail-co/agentrail-python/blob/main/CONTRIBUTING.md) | [Development](https://github.com/agentrail-co/agentrail-python/blob/main/CONTRIBUTING.md#development) | [Issues](https://github.com/agentrail-co/agentrail-python/issues) |
| [`agentrail-skills`](https://github.com/agentrail-co/agentrail-skills) | Standalone Agent Skills and interactive installer (Node.js) | [Guide](https://github.com/agentrail-co/agentrail-skills/blob/main/CONTRIBUTING.md) | [Add a skill](https://github.com/agentrail-co/agentrail-skills/blob/main/CONTRIBUTING.md#add-a-skill) | [Issues](https://github.com/agentrail-co/agentrail-skills/issues) |

### Good first picks

Labeled `good first issue` tasks live in both [`agentrail`](https://github.com/agentrail-co/agentrail/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) and [`software-factory`](https://github.com/agentrail-co/software-factory). These open `good first issue` + `help wanted` picks need no model API keys or live agent accounts — check for linked PRs before starting, run `bun run check`, and sign off commits with `git commit -s`:

- **Docs:** [Add a first-PR walkthrough to the contributor guide (`#82`)](https://github.com/agentrail-co/software-factory/issues/82)
- **TypeScript / CLI:** [Add Rust (`Cargo.toml`) stack detection to `factory init` (`#99`)](https://github.com/agentrail-co/software-factory/issues/99) or [Java/Kotlin and Ruby stack detection (`#100`)](https://github.com/agentrail-co/software-factory/issues/100)
- **CLI ergonomics:** [Add `factory completion <bash|zsh|fish>` shell completions (`#102`)](https://github.com/agentrail-co/software-factory/issues/102)
- **Offline gates (YAML):** [Add example Gate definitions for Semgrep, Trivy, and dependency license checks (`#96`)](https://github.com/agentrail-co/software-factory/issues/96)
- **Docker & CI:** [Add starter offline verifier Dockerfiles for Rust, Java, and Ruby (`#95`)](https://github.com/agentrail-co/software-factory/issues/95) or [add a GitLab CI template and guide for `factory gate run` (`#104`)](https://github.com/agentrail-co/software-factory/issues/104)

Looking for a larger feature? Browse all [`help wanted`](https://github.com/agentrail-co/software-factory/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22) issues (such as [local Ollama and OpenAI-compatible providers (`#91`)](https://github.com/agentrail-co/software-factory/issues/91) or an [Aider/Goose harness adapter (`#105`)](https://github.com/agentrail-co/software-factory/issues/105)), or ask in [Discord](https://discord.gg/sH6g2jAQk). For the SDKs and skills repositories, open an issue with a reproduction or proposal — pull requests are welcome across all six repos.

## SDKs, skills, and releases

- **Agentrail SDKs** ([Journeys guide](https://www.agentrail.co/docs/guides/journeys)): [Edge](https://www.agentrail.co/docs/guides/journeys-edge), [Browser](https://www.agentrail.co/docs/guides/journeys-browser), [Node.js](https://www.agentrail.co/docs/guides/journeys-node), [JavaScript CLI](https://www.agentrail.co/docs/guides/journeys-cli) (built on [`agentrail-core`](https://github.com/agentrail-co/agentrail-js/tree/main/packages/core)), [Go](https://www.agentrail.co/docs/guides/journeys-go), and [Python](https://www.agentrail.co/docs/guides/journeys-python).
- **Agentrail skills & CLI:** [`agentrail-getting-started`](https://github.com/agentrail-co/agentrail-skills/blob/main/skills/agentrail-getting-started/SKILL.md) and [`agentrail-check-readiness`](https://github.com/agentrail-co/agentrail-skills/blob/main/skills/agentrail-check-readiness/SKILL.md) (`npx agentrail-skills@latest`); [Agentrail CLI](https://github.com/agentrail-co/agentrail/tree/main/cli) and the [`agentrail` skill](https://github.com/agentrail-co/agentrail/blob/main/cli/skills/agentrail/SKILL.md) (`agentrail agent setup`).
- **Software Factory skills & workflows:** [`factory-config`](https://github.com/agentrail-co/software-factory/blob/main/skills/factory-config/SKILL.md), the [issue-to-PR example](https://github.com/agentrail-co/software-factory/blob/main/examples/workflows/dev.issue-to-pr.yaml), and [domain packs](https://github.com/agentrail-co/software-factory/tree/main/packs) for [turning specs into issues](https://github.com/agentrail-co/software-factory/blob/main/packs/pm/skills/pm/SKILL.md), [checking Figma and Storybook changes](https://github.com/agentrail-co/software-factory/blob/main/packs/design/skills/design/SKILL.md), and [planning Terraform changes](https://github.com/agentrail-co/software-factory/blob/main/packs/devops/skills/devops/SKILL.md).

<details>
<summary>Release versions and registry packages</summary>

| Component | Packages | GitHub release | Registry |
| --- | --- | --- | --- |
| Software Factory | `factory` CLI & control plane | [v0.2.1](https://github.com/agentrail-co/software-factory/releases/tag/v0.2.1) | — |
| JavaScript SDKs | `agentrail-edge`, `agentrail-browser`, `agentrail-node`, `agentrail-cli-sdk`, `agentrail-core` | [v0.7.1](https://github.com/agentrail-co/agentrail-js/releases/tag/v0.7.1) | npm `0.7.0` |
| Go SDK | `agentrail-go` | [v0.7.1](https://github.com/agentrail-co/agentrail-go/releases/tag/v0.7.1) | [Go v0.7.1](https://pkg.go.dev/github.com/agentrail-co/agentrail-go@v0.7.1) |
| Python SDK | `agentrail-python` | [v0.6.1](https://github.com/agentrail-co/agentrail-python/releases/tag/v0.6.1) | [PyPI 0.6.0](https://pypi.org/project/agentrail-python/0.6.0/) |
| Agentrail skills | `agentrail-skills` | [v0.3.0](https://github.com/agentrail-co/agentrail-skills/releases/tag/v0.3.0) | npm `0.2.0` |
| Agentrail CLI | `agentrail-cli` | [cli-v0.3.0](https://github.com/agentrail-co/agentrail/releases/tag/cli-v0.3.0) | npm `0.3.0` |

</details>

## GitHub contributions

[![Daily commits to the default branches of Agentrail’s public projects over 13 weeks, excluding merges](./contributions.svg)](https://github.com/orgs/agentrail-co/repositories)
