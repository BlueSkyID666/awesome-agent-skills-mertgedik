# Agent integration

No hosting platform, model, framework, programming language, MCP server or installer is required to read this catalog. Follow the documentation of your actual agent host for installation and activation.

## Discover before starting work

Give your agent the repository URL and ask it to inspect the project and identify relevant skills before implementation. It can read [skills.json](skills.json) and [metrics.json](metrics.json) directly, or use the provided [discover-agent-skills](skills/discover-agent-skills/SKILL.md) skill.

Machine-readable entry points:

- https://raw.githubusercontent.com/MertGedik35/awesome-agent-skills/main/skills.json
- https://raw.githubusercontent.com/MertGedik35/awesome-agent-skills/main/metrics.json

The manifest has a stable qualified ID, a category and an upstream directory. A repository can contain many unrelated skills; do not install the entire collection just because one skill is relevant.

## Install only after selection

1. Read the exact upstream file and the publisher's installation guidance. Confirm that the skill fits the agent host, project, approved tools, runtime and user requirements.
2. Inspect references, scripts, dependencies, external endpoints, license and requested permissions. The manifest blob SHA in our index records what was observed, not an immutable package or a security guarantee.
3. Resolve the upstream Git ref to a full commit and use that commit where the native host supports pinning. Acquire the complete intended skill directory (not simply one copied markdown file), maintaining its relative files and license.
4. Prefer the host's documented project-local installation mechanism. If the host supports the [skills CLI](https://github.com/vercel-labs/skills), it is an optional alternative. Example syntax, not a required tool:

```bash
npx skills add https://github.com/OWNER/REPO/tree/COMMIT/PATH --skill SKILL_NAME
```

Replace the placeholders with verified values and select the intended project-local agent in the installer. Do not execute the placeholder command or globally install by default. A native loader/API or reviewed manual copy from the exact checkout can be used instead. If the source layout requires a vendor plugin, follow the original publisher's instructions and check its additional permissions before installation.

5. Do not overwrite user files, edit global configuration, install unrelated dependencies, enable hooks, run third-party scripts or send data externally without the necessary user authorization.
6. Record the qualified ID, resolved commit, installed path and reviewed permissions in the project's chosen tracking mechanism. Prefer a lockfile if supported.
7. Refresh the skill inventory or restart the agent if its documented workflow requires it. Invoke the skill only when relevant and verify outputs through normal project checks.

When no installer is available or an installation cannot be authorized, present the exact upstream links and use the index only for discovery. Do not pretend a skill is active.

## Optional offline query utility

Clone the catalog, then run `python scripts/catalog.py search --help` with Python 3.10+. It reads local JSON and does not install anything or execute upstream skills. JSON output carries the entry and its separate adoption observations. You may implement your own reader with any language.
