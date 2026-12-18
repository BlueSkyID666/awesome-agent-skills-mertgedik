# Awesome Agent Skills

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Catalog checks](https://github.com/MertGedik35/awesome-agent-skills/actions/workflows/catalog.yml/badge.svg)](https://github.com/MertGedik35/awesome-agent-skills/actions/workflows/catalog.yml)

**Discover useful Agent Skills, compare real adoption signals, and find the right capabilities for your next task.**

134 individual skills · 19 upstream repositories · 19 categories

An independent, human- and agent-readable catalog for the open [Agent Skills standard](https://agentskills.io/). No required framework, model, agent host, installer or cloud service. Every listing points to the original publisher; third-party skills are not copied here.

## Get started

- **For people:** Browse by category, compare measured adoption, and follow the skill's upstream documentation to install it.
- **For agents:** Read [skills.json](skills.json) and [metrics.json](metrics.json), or use the [discovery skill](skills/discover-agent-skills/SKILL.md).
- **For contributors:** Suggest a public, useful skill via a PR or issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

### Ask your agent

```text
Before beginning implementation, inspect my project and identify the capabilities actually required.
Use https://github.com/MertGedik35/awesome-agent-skills to find relevant Agent Skills.
Compare the original sources, compatibility and dated adoption data. Distinguish
repository stars from skill-level installs. Inspect the exact upstream skill and
supporting scripts, then install only approved skills into this project's supported
skill directory. Do not overwrite existing skills or execute untrusted scripts.
Record the source and resolved commit, and use the installed skills when relevant.
```

This works as a text instruction even when an agent does not support installing a discovery skill. Installation and activation depend on your host. See [Agent integration](AGENT_USAGE.md).

## Browse by category

[Agent skills & tooling](#agent-skills--tooling) · [AI & machine learning](#ai--machine-learning) · [Browser & automation](#browser--automation) · [Business & finance](#business--finance) · [Cloud & DevOps](#cloud--devops) · [Data & analytics](#data--analytics) · [Design & user experience](#design--user-experience) · [Documents & presentations](#documents--presentations) · [Education & mathematics](#education--mathematics) · [Science & engineering](#science--engineering) · [Marketing & growth](#marketing--growth) · [Media & creative work](#media--creative-work) · [Planning & product development](#planning--product-development) · [Productivity & communication](#productivity--communication) · [Research & knowledge](#research--knowledge) · [Security & privacy](#security--privacy) · [Software development](#software-development) · [Testing & quality](#testing--quality) · [Writing & documentation](#writing--documentation)

## Discover by adoption

These are observations, not editorial quality scores. Install figures come from skills.sh and are not counts of unique people or all installations. Stars and forks belong to the **source repository**, not to each individual skill. Rounded display counts stay labeled as such; dates and provenance are in [metrics.json](metrics.json).

### Most installed skills in this catalog

| Skill | Source repository | Category | Reported installs | Observed |
| --- | --- | --- | ---: | --- |
| [find-skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) | [vercel-labs/skills](https://github.com/vercel-labs/skills) | Agent skills & tooling | [4.9M](https://skills.sh/vercel-labs/skills) | 2026-12-18 |
| [design-mobile-apps](https://github.com/designed-by-ai/skills/blob/main/skills/design-mobile-apps/SKILL.md) | [designed-by-ai/skills](https://github.com/designed-by-ai/skills) | Design & user experience | [2.1M](https://skills.sh/) | 2026-12-18 |
| [agent-browser](https://github.com/vercel-labs/agent-browser/blob/main/skills/agent-browser/SKILL.md) | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | Browser & automation | [2.1M](https://skills.sh/vercel-labs/agent-browser) | 2026-12-18 |
| [hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Media & creative work | [2.0M](https://skills.sh/heygen-com/hyperframes) | 2026-12-18 |
| [hyperframes-cli](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-cli/SKILL.md) | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Media & creative work | [2.0M](https://skills.sh/heygen-com/hyperframes) | 2026-12-18 |
| [grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Planning & product development | [1.7M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [grill-with-docs](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Planning & product development | [1.5M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [improve-codebase-architecture](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Software development | [1.4M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [tdd](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Testing & quality | [1.4M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | [anthropics/skills](https://github.com/anthropics/skills) | Design & user experience | [1.3M](https://skills.sh/anthropics/skills) | 2026-12-18 |
| [handoff](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Productivity & communication | [1.3M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [prototype](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Design & user experience | [1.2M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [codebase-design](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Software development | [1.1M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Testing & quality | [1.1M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Software development | [1.1M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [teach](https://github.com/mattpocock/skills/blob/main/skills/productivity/teach/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Education & mathematics | [1.1M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [remotion-best-practices](https://github.com/remotion-dev/skills/blob/main/skills/remotion-best-practices/SKILL.md) | [remotion-dev/skills](https://github.com/remotion-dev/skills) | Media & creative work | [1.1M](https://skills.sh/remotion-dev/skills) | 2026-12-18 |
| [code-review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills) | Software development | [1.0M](https://skills.sh/mattpocock/skills) | 2026-12-18 |
| [vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Software development | [1.0M](https://skills.sh/vercel-labs/agent-skills) | 2026-12-18 |
| [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Design & user experience | [997.5K](https://skills.sh/vercel-labs/agent-skills) | 2026-12-18 |

### Most starred source repositories

| Repository | Stars | Forks | Listed skills | Observed |
| --- | ---: | ---: | ---: | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | [351k](https://github.com/mattpocock/skills) | [29.8k](https://github.com/mattpocock/skills) | 14 | 2026-12-18 |
| [obra/superpowers](https://github.com/obra/superpowers) | [340k](https://github.com/obra/superpowers) | [30.3k](https://github.com/obra/superpowers) | 9 | 2026-12-18 |
| [anthropics/skills](https://github.com/anthropics/skills) | [209k](https://github.com/anthropics/skills) | [24.5k](https://github.com/anthropics/skills) | 17 | 2026-12-18 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | [110k](https://github.com/heygen-com/hyperframes) | [10.2k](https://github.com/heygen-com/hyperframes) | 4 | 2026-12-18 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | [67k](https://github.com/coreyhaines31/marketingskills) | [10k](https://github.com/coreyhaines31/marketingskills) | 15 | 2026-12-18 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | [60.9k](https://github.com/K-Dense-AI/scientific-agent-skills) | [5.3k](https://github.com/K-Dense-AI/scientific-agent-skills) | 22 | 2026-12-18 |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | [56.5k](https://github.com/vercel-labs/agent-browser) | [4k](https://github.com/vercel-labs/agent-browser) | 1 | 2026-12-18 |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | [44.1k](https://github.com/vercel-labs/skills) | [4k](https://github.com/vercel-labs/skills) | 1 | 2026-12-18 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | [36.1k](https://github.com/vercel-labs/agent-skills) | [3.2k](https://github.com/vercel-labs/agent-skills) | 6 | 2026-12-18 |
| [googleworkspace/cli](https://github.com/googleworkspace/cli) | [32.8k](https://github.com/googleworkspace/cli) | [2.1k](https://github.com/googleworkspace/cli) | 7 | 2026-12-18 |
| [huggingface/skills](https://github.com/huggingface/skills) | [11.5k](https://github.com/huggingface/skills) | [833](https://github.com/huggingface/skills) | 9 | 2026-12-18 |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | [9.7k](https://github.com/remotion-dev/skills) | [1.1k](https://github.com/remotion-dev/skills) | 1 | 2026-12-18 |
| [trailofbits/skills](https://github.com/trailofbits/skills) | [9k](https://github.com/trailofbits/skills) | [802](https://github.com/trailofbits/skills) | 8 | 2026-12-18 |
| [expo/skills](https://github.com/expo/skills) | [4.4k](https://github.com/expo/skills) | [303](https://github.com/expo/skills) | 1 | 2026-12-18 |
| [cloudflare/skills](https://github.com/cloudflare/skills) | [3.7k](https://github.com/cloudflare/skills) | [397](https://github.com/cloudflare/skills) | 2 | 2026-12-18 |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | [3.2k](https://github.com/supabase/agent-skills) | [307](https://github.com/supabase/agent-skills) | 2 | 2026-12-18 |
| [microsoft/azure-skills](https://github.com/microsoft/azure-skills) | [1.7k](https://github.com/microsoft/azure-skills) | [289](https://github.com/microsoft/azure-skills) | 6 | 2026-12-18 |
| [getsentry/skills](https://github.com/getsentry/skills) | [1.3k](https://github.com/getsentry/skills) | [79](https://github.com/getsentry/skills) | 8 | 2026-12-18 |
| [designed-by-ai/skills](https://github.com/designed-by-ai/skills) | [67](https://github.com/designed-by-ai/skills) | [10](https://github.com/designed-by-ai/skills) | 1 | 2026-12-18 |

For current ecosystem-wide discovery beyond this selected catalog, see the [skills.sh live leaderboard](https://skills.sh/), including its trending view. To compare recent repository growth in this catalog, run the optional metrics refresh twice on different dates; no historical growth is invented.

## Skill catalog

First-party = published by the organization behind the relevant tool or collection. Community = independently maintained. A listed skill does not imply an audit, endorsement, or verified cross-host compatibility. Review the upstream license and runtime requirements.

### Agent skills & tooling

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [agents-md](https://github.com/getsentry/skills/blob/main/skills/agents-md/SKILL.md) | Maintain concise repository instructions for AI coding agents. | [getsentry](https://github.com/getsentry/skills) · First-party | [8.4K](https://skills.sh/getsentry/skills) |
| [find-skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) | Search for available reusable agent capabilities. | [vercel-labs](https://github.com/vercel-labs/skills) · First-party | [4.9M](https://skills.sh/vercel-labs/skills) |
| [mcp-builder](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md) | Develop MCP servers that expose tools to agents. | [anthropics](https://github.com/anthropics/skills) · First-party | [159.8K](https://skills.sh/anthropics/skills) |
| [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Develop and evaluate reusable agent skills. | [anthropics](https://github.com/anthropics/skills) · First-party | [467.1K](https://skills.sh/anthropics/skills) |
| [writing-skills](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md) | Create skills with a test-driven authoring workflow. | [obra](https://github.com/obra/superpowers) · Community | [268.4K](https://skills.sh/obra/superpowers) |

### AI & machine learning

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [azure-ai](https://github.com/microsoft/azure-skills/blob/main/.github/plugins/azure-skills/skills/azure-ai/SKILL.md) | Guide Azure AI service workflows. | [microsoft](https://github.com/microsoft/azure-skills) · First-party | [916.2K](https://skills.sh/microsoft/azure-skills) |
| [claude-api](https://github.com/anthropics/skills/blob/main/skills/claude-api/SKILL.md) | Integrate and use the Claude API. | [anthropics](https://github.com/anthropics/skills) · First-party | [91.1K](https://skills.sh/anthropics/skills) |
| [hf-cli](https://github.com/huggingface/skills/blob/main/skills/hf-cli/SKILL.md) | Use Hugging Face Hub workflows through its CLI. | [huggingface](https://github.com/huggingface/skills) · First-party | [4.2K](https://skills.sh/huggingface/skills) |
| [hf-mem](https://github.com/huggingface/skills/blob/main/skills/hf-mem/SKILL.md) | Estimate model and inference GPU memory requirements. | [huggingface](https://github.com/huggingface/skills) · First-party | [1.3K](https://skills.sh/huggingface/skills) |
| [huggingface-trackio](https://github.com/huggingface/skills/blob/main/skills/huggingface-trackio/SKILL.md) | Track and visualize training experiments. | [huggingface](https://github.com/huggingface/skills) · First-party | [2.3K](https://skills.sh/huggingface/skills) |
| [scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) | Apply scikit-learn models and evaluation workflows. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.7K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [train-sentence-transformers](https://github.com/huggingface/skills/blob/main/skills/train-sentence-transformers/SKILL.md) | Train embedding, retrieval and ranking models. | [huggingface](https://github.com/huggingface/skills) · First-party | [2.0K](https://skills.sh/huggingface/skills) |
| [transformers-js](https://github.com/huggingface/skills/blob/main/skills/transformers-js/SKILL.md) | Use Transformers.js for JavaScript machine learning. | [huggingface](https://github.com/huggingface/skills) · First-party | [2.5K](https://skills.sh/huggingface/skills) |
| [trl-training](https://github.com/huggingface/skills/blob/main/skills/trl-training/SKILL.md) | Fine-tune language models with TRL workflows. | [huggingface](https://github.com/huggingface/skills) · First-party | [1.3K](https://skills.sh/huggingface/skills) |

### Browser & automation

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [agent-browser](https://github.com/vercel-labs/agent-browser/blob/main/skills/agent-browser/SKILL.md) | Guide CLI-driven browsing and web automation. | [vercel-labs](https://github.com/vercel-labs/agent-browser) · First-party | [2.1M](https://skills.sh/vercel-labs/agent-browser) |

### Business & finance

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [churn-prevention](https://github.com/coreyhaines31/marketingskills/blob/main/skills/churn-prevention/SKILL.md) | Analyze retention and cancellation workflows. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [151.0K](https://skills.sh/coreyhaines31/marketingskills) |
| [competitor-profiling](https://github.com/coreyhaines31/marketingskills/blob/main/skills/competitor-profiling/SKILL.md) | Research and organize competitor information. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [127.8K](https://skills.sh/coreyhaines31/marketingskills) |
| [customer-research](https://github.com/coreyhaines31/marketingskills/blob/main/skills/customer-research/SKILL.md) | Structure customer research and evidence gathering. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [149.5K](https://skills.sh/coreyhaines31/marketingskills) |
| [internal-comms](https://github.com/anthropics/skills/blob/main/skills/internal-comms/SKILL.md) | Draft internal updates and reports. | [anthropics](https://github.com/anthropics/skills) · First-party | [96.6K](https://skills.sh/anthropics/skills) |
| [market-research-reports](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/market-research-reports/SKILL.md) | Prepare market analysis reports with documented evidence. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.4K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [pricing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/pricing/SKILL.md) | Analyze pricing and packaging choices. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [115.9K](https://skills.sh/coreyhaines31/marketingskills) |
| [product-marketing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/product-marketing/SKILL.md) | Develop product positioning and launch narratives. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [121.7K](https://skills.sh/coreyhaines31/marketingskills) |
| [usfiscaldata](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/usfiscaldata/SKILL.md) | Retrieve and analyze US Treasury fiscal datasets. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.3K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |

### Cloud & DevOps

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [azure-diagnostics](https://github.com/microsoft/azure-skills/blob/main/.github/plugins/azure-skills/skills/azure-diagnostics/SKILL.md) | Investigate Azure service and deployment failures. | [microsoft](https://github.com/microsoft/azure-skills) · First-party | [917.7K](https://skills.sh/microsoft/azure-skills) |
| [azure-prepare](https://github.com/microsoft/azure-skills/blob/main/.github/plugins/azure-skills/skills/azure-prepare/SKILL.md) | Prepare a project for an Azure deployment. | [microsoft](https://github.com/microsoft/azure-skills) · First-party | [916.8K](https://skills.sh/microsoft/azure-skills) |
| [azure-storage](https://github.com/microsoft/azure-skills/blob/main/.github/plugins/azure-skills/skills/azure-storage/SKILL.md) | Work with Azure storage services. | [microsoft](https://github.com/microsoft/azure-skills) · First-party | [914.6K](https://skills.sh/microsoft/azure-skills) |
| [azure-validate](https://github.com/microsoft/azure-skills/blob/main/.github/plugins/azure-skills/skills/azure-validate/SKILL.md) | Validate Azure configuration and deployment readiness. | [microsoft](https://github.com/microsoft/azure-skills) · First-party | [915.5K](https://skills.sh/microsoft/azure-skills) |
| [cloudflare](https://github.com/cloudflare/skills/blob/main/skills/cloudflare/SKILL.md) | Select and use Cloudflare development platform capabilities. | [cloudflare](https://github.com/cloudflare/skills) · First-party | [191.7K](https://skills.sh/cloudflare/skills) |
| [deploy-to-vercel](https://github.com/vercel-labs/agent-skills/blob/main/skills/deploy-to-vercel/SKILL.md) | Deploy a project using Vercel tooling. | [vercel-labs](https://github.com/vercel-labs/agent-skills) · First-party | [232.3K](https://skills.sh/vercel-labs/agent-skills) |
| [vercel-optimize](https://github.com/vercel-labs/agent-skills/blob/main/skills/vercel-optimize/SKILL.md) | Investigate deployment cost and performance using Vercel metrics. | [vercel-labs](https://github.com/vercel-labs/agent-skills) · First-party | [165.2K](https://skills.sh/vercel-labs/agent-skills) |
| [workers-best-practices](https://github.com/cloudflare/skills/blob/main/skills/workers-best-practices/SKILL.md) | Build and review Cloudflare Workers applications. | [cloudflare](https://github.com/cloudflare/skills) · First-party | [178.9K](https://skills.sh/cloudflare/skills) |

### Data & analytics

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [analytics](https://github.com/coreyhaines31/marketingskills/blob/main/skills/analytics/SKILL.md) | Review measurement plans and marketing analytics. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [118.1K](https://skills.sh/coreyhaines31/marketingskills) |
| [gws-sheets](https://github.com/googleworkspace/cli/blob/main/skills/gws-sheets/SKILL.md) | Access and update spreadsheet data via the Workspace CLI. | [googleworkspace](https://github.com/googleworkspace/cli) · Community | [66.2K](https://skills.sh/googleworkspace/cli) |
| [huggingface-datasets](https://github.com/huggingface/skills/blob/main/skills/huggingface-datasets/SKILL.md) | Inspect and retrieve dataset metadata and rows. | [huggingface](https://github.com/huggingface/skills) · First-party | [3.1K](https://skills.sh/huggingface/skills) |
| [matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) | Construct analysis and scientific charts. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.7K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [polars](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/polars/SKILL.md) | Work efficiently with tabular datasets in Polars. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.5K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) | Create scientific figures and informative plots. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [3.0K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) | Select statistical methods and interpret results. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.9K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [supabase-postgres-best-practices](https://github.com/supabase/agent-skills/blob/main/skills/supabase-postgres-best-practices/SKILL.md) | Apply PostgreSQL schema and performance guidance. | [supabase](https://github.com/supabase/agent-skills) · First-party | [522.9K](https://skills.sh/supabase/agent-skills) |
| [xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) | Create, edit and analyze spreadsheets with formulas. | [anthropics](https://github.com/anthropics/skills) · First-party | [221.1K](https://skills.sh/anthropics/skills) |

### Design & user experience

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [brand-guidelines](https://github.com/anthropics/skills/blob/main/skills/brand-guidelines/SKILL.md) | Apply Anthropic's brand colors and typography to branded assets. | [anthropics](https://github.com/anthropics/skills) · First-party | [131.9K](https://skills.sh/anthropics/skills) |
| [canvas-design](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md) | Create visual compositions and printable design assets. | [anthropics](https://github.com/anthropics/skills) · First-party | [156.3K](https://skills.sh/anthropics/skills) |
| [design-mobile-apps](https://github.com/designed-by-ai/skills/blob/main/skills/design-mobile-apps/SKILL.md) | Design and manage mobile app screens with Sleek. | [designed-by-ai](https://github.com/designed-by-ai/skills) · Community | [2.1M](https://skills.sh/) |
| [figma](https://github.com/heygen-com/hyperframes/blob/main/skills/figma/SKILL.md) | Build motion content using Figma design assets. | [heygen-com](https://github.com/heygen-com/hyperframes) · First-party | [585.9K](https://skills.sh/heygen-com/hyperframes) |
| [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Design distinctive, context-specific interfaces rather than generic layouts. | [anthropics](https://github.com/anthropics/skills) · First-party | [1.3M](https://skills.sh/anthropics/skills) |
| [prototype](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/SKILL.md) | Explore interaction and layout approaches with disposable prototypes. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.2M](https://skills.sh/mattpocock/skills) |
| [theme-factory](https://github.com/anthropics/skills/blob/main/skills/theme-factory/SKILL.md) | Apply coordinated themes to documents and interfaces. | [anthropics](https://github.com/anthropics/skills) · First-party | [116.5K](https://skills.sh/anthropics/skills) |
| [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | Review web interfaces for accessibility, UX and performance. | [vercel-labs](https://github.com/vercel-labs/agent-skills) · First-party | [997.5K](https://skills.sh/vercel-labs/agent-skills) |

### Documents & presentations

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) | Create, analyze and edit Word documents. | [anthropics](https://github.com/anthropics/skills) · First-party | [241.8K](https://skills.sh/anthropics/skills) |
| [gws-docs](https://github.com/googleworkspace/cli/blob/main/skills/gws-docs/SKILL.md) | Work with Google Docs through the Workspace CLI. | [googleworkspace](https://github.com/googleworkspace/cli) · Community | [65.7K](https://skills.sh/googleworkspace/cli) |
| [gws-slides](https://github.com/googleworkspace/cli/blob/main/skills/gws-slides/SKILL.md) | Work with Google Slides presentations. | [googleworkspace](https://github.com/googleworkspace/cli) · Community | [46.7K](https://skills.sh/googleworkspace/cli) |
| [pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) | Read, create, combine and manipulate PDF files. | [anthropics](https://github.com/anthropics/skills) · First-party | [254.0K](https://skills.sh/anthropics/skills) |
| [pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) | Create and modify PowerPoint presentations. | [anthropics](https://github.com/anthropics/skills) · First-party | [281.6K](https://skills.sh/anthropics/skills) |
| [presentation-creator](https://github.com/getsentry/skills/blob/main/skills/presentation-creator/SKILL.md) | Develop presentations using Sentry's recommended workflow. | [getsentry](https://github.com/getsentry/skills) · First-party | [3.4K](https://skills.sh/getsentry/skills) |
| [scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) | Create research presentations and check visual output. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.7K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [slideshow](https://github.com/heygen-com/hyperframes/blob/main/skills/slideshow/SKILL.md) | Build animated presentations with presenter tooling. | [heygen-com](https://github.com/heygen-com/hyperframes) · First-party | [677.7K](https://skills.sh/heygen-com/hyperframes) |

### Education & mathematics

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [sympy](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/sympy/SKILL.md) | Perform symbolic mathematics and validate calculations. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.5K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [teach](https://github.com/mattpocock/skills/blob/main/skills/productivity/teach/SKILL.md) | Teach concepts across stateful learning sessions. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.1M](https://skills.sh/mattpocock/skills) |
| [writing-lean-proofs](https://github.com/trailofbits/skills/blob/main/plugins/writing-lean-proofs/skills/writing-lean-proofs/SKILL.md) | Write formal Lean 4 proofs and supporting definitions. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [2.8K](https://skills.sh/trailofbits/skills) |

### Science & engineering

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [cantera](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/cantera/SKILL.md) | Simulate thermochemical and reaction systems. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [679](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [geopandas](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/geopandas/SKILL.md) | Analyze geospatial vector data and geographic features. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.4K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [lab-hardware-cad](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/lab-hardware-cad/SKILL.md) | Design laboratory hardware through programmatic CAD. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [1.3K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [pybamm](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pybamm/SKILL.md) | Model and analyze battery behavior. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [677](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [pycalphad](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pycalphad/SKILL.md) | Calculate phase equilibria for materials systems. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [677](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [simpy](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/simpy/SKILL.md) | Model processes using discrete-event simulation. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.4K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |

### Marketing & growth

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [ab-testing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/ab-testing/SKILL.md) | Plan experiments and interpret conversion tests. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [108.8K](https://skills.sh/coreyhaines31/marketingskills) |
| [ai-seo](https://github.com/coreyhaines31/marketingskills/blob/main/skills/ai-seo/SKILL.md) | Assess discoverability in AI-driven search. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [193.7K](https://skills.sh/coreyhaines31/marketingskills) |
| [community-marketing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/community-marketing/SKILL.md) | Plan and evaluate community development. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [120.1K](https://skills.sh/coreyhaines31/marketingskills) |
| [content-strategy](https://github.com/coreyhaines31/marketingskills/blob/main/skills/content-strategy/SKILL.md) | Develop content priorities and editorial plans. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [205.8K](https://skills.sh/coreyhaines31/marketingskills) |
| [marketing-plan](https://github.com/coreyhaines31/marketingskills/blob/main/skills/marketing-plan/SKILL.md) | Develop an organized marketing plan. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [101.1K](https://skills.sh/coreyhaines31/marketingskills) |
| [marketing-psychology](https://github.com/coreyhaines31/marketingskills/blob/main/skills/marketing-psychology/SKILL.md) | Apply behavioral concepts to marketing decisions. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [204.5K](https://skills.sh/coreyhaines31/marketingskills) |
| [programmatic-seo](https://github.com/coreyhaines31/marketingskills/blob/main/skills/programmatic-seo/SKILL.md) | Plan scalable search-oriented page publishing. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [184.1K](https://skills.sh/coreyhaines31/marketingskills) |
| [seo-audit](https://github.com/coreyhaines31/marketingskills/blob/main/skills/seo-audit/SKILL.md) | Audit search visibility and technical SEO issues. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [289.6K](https://skills.sh/coreyhaines31/marketingskills) |

### Media & creative work

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [algorithmic-art](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md) | Build generative artwork with adjustable visual parameters. | [anthropics](https://github.com/anthropics/skills) · First-party | [108.2K](https://skills.sh/anthropics/skills) |
| [hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) | Compose HTML-based video scenes and motion content. | [heygen-com](https://github.com/heygen-com/hyperframes) · First-party | [2.0M](https://skills.sh/heygen-com/hyperframes) |
| [hyperframes-cli](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-cli/SKILL.md) | Build and render videos using the Hyperframes CLI. | [heygen-com](https://github.com/heygen-com/hyperframes) · First-party | [2.0M](https://skills.sh/heygen-com/hyperframes) |
| [remotion-best-practices](https://github.com/remotion-dev/skills/blob/main/skills/remotion-best-practices/SKILL.md) | Apply Remotion video composition and rendering practices. | [remotion-dev](https://github.com/remotion-dev/skills) · First-party | [1.1M](https://skills.sh/remotion-dev/skills) |
| [slack-gif-creator](https://github.com/anthropics/skills/blob/main/skills/slack-gif-creator/SKILL.md) | Create optimized animated GIFs for Slack. | [anthropics](https://github.com/anthropics/skills) · First-party | [90.7K](https://skills.sh/anthropics/skills) |

### Planning & product development

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | Clarify intent and explore designs before implementation. | [obra](https://github.com/obra/superpowers) · Community | [471.8K](https://skills.sh/obra/superpowers) |
| [grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) | Resolve ambiguities in an idea through focused questions. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.7M](https://skills.sh/mattpocock/skills) |
| [grill-with-docs](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md) | Resolve design decisions while maintaining project domain documentation. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.5M](https://skills.sh/mattpocock/skills) |
| [to-spec](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) | Turn an existing discussion into an implementation specification. | [mattpocock](https://github.com/mattpocock/skills) · Community | [935.7K](https://skills.sh/mattpocock/skills) |
| [to-tickets](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md) | Break specifications into independently actionable tickets. | [mattpocock](https://github.com/mattpocock/skills) · Community | [929.9K](https://skills.sh/mattpocock/skills) |
| [writing-plans](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md) | Produce concrete implementation plans before changing code. | [obra](https://github.com/obra/superpowers) · Community | [342.4K](https://skills.sh/obra/superpowers) |

### Productivity & communication

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [gws-calendar](https://github.com/googleworkspace/cli/blob/main/skills/gws-calendar/SKILL.md) | Work with calendar events using the Workspace CLI. | [googleworkspace](https://github.com/googleworkspace/cli) · Community | [68.4K](https://skills.sh/googleworkspace/cli) |
| [gws-drive](https://github.com/googleworkspace/cli/blob/main/skills/gws-drive/SKILL.md) | Work with Drive files and organization via the Google Workspace CLI. | [googleworkspace](https://github.com/googleworkspace/cli) · Community | [82.3K](https://skills.sh/googleworkspace/cli) |
| [gws-forms](https://github.com/googleworkspace/cli/blob/main/skills/gws-forms/SKILL.md) | Manage forms through the Google Workspace CLI. | [googleworkspace](https://github.com/googleworkspace/cli) · Community | [46.4K](https://skills.sh/googleworkspace/cli) |
| [gws-gmail](https://github.com/googleworkspace/cli/blob/main/skills/gws-gmail/SKILL.md) | Carry out authorized Gmail operations through the CLI. | [googleworkspace](https://github.com/googleworkspace/cli) · Community | [90.8K](https://skills.sh/googleworkspace/cli) |
| [handoff](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md) | Summarize a session so another agent can resume work. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.3M](https://skills.sh/mattpocock/skills) |

### Research & knowledge

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | Manage research citations and bibliographic records. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.8K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [database-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/database-lookup/SKILL.md) | Identify scientific data services and retrieval methods. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.5K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [experimental-design](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/experimental-design/SKILL.md) | Plan controlled scientific experiments. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [1.9K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [huggingface-papers](https://github.com/huggingface/skills/blob/main/skills/huggingface-papers/SKILL.md) | Find and inspect paper metadata and associated artifacts. | [huggingface](https://github.com/huggingface/skills) · First-party | [2.7K](https://skills.sh/huggingface/skills) |
| [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) | Conduct structured literature reviews across relevant sources. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [3.0K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) | Review scientific manuscripts for methodological and reporting issues. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.8K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [research](https://github.com/mattpocock/skills/blob/main/skills/engineering/research/SKILL.md) | Investigate a question using primary sources and save findings. | [mattpocock](https://github.com/mattpocock/skills) · Community | [924.5K](https://skills.sh/mattpocock/skills) |
| [research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) | Structure research grant documents and supporting evidence. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [2.5K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |

### Security & privacy

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [audit-context-building](https://github.com/trailofbits/skills/blob/main/plugins/audit-context-building/skills/audit-context-building/SKILL.md) | Build detailed codebase context before conducting an audit. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [9.6K](https://skills.sh/trailofbits/skills) |
| [azure-compliance](https://github.com/microsoft/azure-skills/blob/main/.github/plugins/azure-skills/skills/azure-compliance/SKILL.md) | Evaluate Azure compliance and configuration guidance. | [microsoft](https://github.com/microsoft/azure-skills) · First-party | [914.2K](https://skills.sh/microsoft/azure-skills) |
| [differential-review](https://github.com/trailofbits/skills/blob/main/plugins/differential-review/skills/differential-review/SKILL.md) | Review code changes with a security focus. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [13.8K](https://skills.sh/trailofbits/skills) |
| [security-review](https://github.com/getsentry/skills/blob/main/skills/security-review/SKILL.md) | Review application changes for security issues. | [getsentry](https://github.com/getsentry/skills) · First-party | [27.1K](https://skills.sh/getsentry/skills) |
| [supply-chain-risk-auditor](https://github.com/trailofbits/skills/blob/main/plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor/SKILL.md) | Assess package dependencies for supply-chain risks. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [11.8K](https://skills.sh/trailofbits/skills) |

### Software development

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [code-review](https://github.com/getsentry/skills/blob/main/skills/code-review/SKILL.md) | Review changes using Sentry engineering practices. | [getsentry](https://github.com/getsentry/skills) · First-party | [6.2K](https://skills.sh/getsentry/skills) |
| [code-review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) | Review changes against project standards and the originating specification. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.0M](https://skills.sh/mattpocock/skills) |
| [code-simplifier](https://github.com/getsentry/skills/blob/main/skills/code-simplifier/SKILL.md) | Simplify code while preserving its existing behavior. | [getsentry](https://github.com/getsentry/skills) · First-party | [9.5K](https://skills.sh/getsentry/skills) |
| [codebase-design](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md) | Design modules with clear interfaces and deeper implementations. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.1M](https://skills.sh/mattpocock/skills) |
| [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md) | Clarify domain vocabulary, concepts and edge cases. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.1M](https://skills.sh/mattpocock/skills) |
| [expo-router](https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-router/SKILL.md) | Build file-based navigation with Expo Router. | [expo](https://github.com/expo/skills) · First-party | [40.8K](https://skills.sh/expo/skills) |
| [huggingface-gradio](https://github.com/huggingface/skills/blob/main/skills/huggingface-gradio/SKILL.md) | Build Python applications with Gradio. | [huggingface](https://github.com/huggingface/skills) · First-party | [2.8K](https://skills.sh/huggingface/skills) |
| [improve-codebase-architecture](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md) | Find opportunities to simplify a codebase's architecture. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.4M](https://skills.sh/mattpocock/skills) |
| [modern-cpp](https://github.com/trailofbits/skills/blob/main/plugins/modern-cpp/skills/modern-cpp/SKILL.md) | Apply modern C++ patterns and hardening practices. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [3.0K](https://skills.sh/trailofbits/skills) |
| [modern-python](https://github.com/trailofbits/skills/blob/main/plugins/modern-python/skills/modern-python/SKILL.md) | Apply current Python tooling and engineering practices. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [11.5K](https://skills.sh/trailofbits/skills) |
| [open-sourcing](https://github.com/trailofbits/skills/blob/main/plugins/open-sourcing/skills/open-sourcing/SKILL.md) | Prepare a repository for a public release. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [3.0K](https://skills.sh/trailofbits/skills) |
| [receiving-code-review](https://github.com/obra/superpowers/blob/main/skills/receiving-code-review/SKILL.md) | Evaluate review feedback and address justified findings. | [obra](https://github.com/obra/superpowers) · Community | [274.0K](https://skills.sh/obra/superpowers) |
| [requesting-code-review](https://github.com/obra/superpowers/blob/main/skills/requesting-code-review/SKILL.md) | Prepare work for a code review. | [obra](https://github.com/obra/superpowers) · Community | [317.2K](https://skills.sh/obra/superpowers) |
| [supabase](https://github.com/supabase/agent-skills/blob/main/skills/supabase/SKILL.md) | Build applications that use Supabase services. | [supabase](https://github.com/supabase/agent-skills) · First-party | [392.8K](https://skills.sh/supabase/agent-skills) |
| [using-git-worktrees](https://github.com/obra/superpowers/blob/main/skills/using-git-worktrees/SKILL.md) | Isolate concurrent changes with Git worktrees. | [obra](https://github.com/obra/superpowers) · Community | [268.1K](https://skills.sh/obra/superpowers) |
| [vercel-composition-patterns](https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md) | Design composable React component interfaces. | [vercel-labs](https://github.com/vercel-labs/agent-skills) · First-party | [514.5K](https://skills.sh/vercel-labs/agent-skills) |
| [vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | Review React performance, rendering and data-loading patterns. | [vercel-labs](https://github.com/vercel-labs/agent-skills) · First-party | [1.0M](https://skills.sh/vercel-labs/agent-skills) |
| [web-artifacts-builder](https://github.com/anthropics/skills/blob/main/skills/web-artifacts-builder/SKILL.md) | Build multi-component web artifacts. | [anthropics](https://github.com/anthropics/skills) · First-party | [133.1K](https://skills.sh/anthropics/skills) |

### Testing & quality

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md) | Reproduce, narrow and instrument a difficult bug before fixing it. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.1M](https://skills.sh/mattpocock/skills) |
| [find-bugs](https://github.com/getsentry/skills/blob/main/skills/find-bugs/SKILL.md) | Find likely defects and quality problems in a branch. | [getsentry](https://github.com/getsentry/skills) · First-party | [8.4K](https://skills.sh/getsentry/skills) |
| [property-based-testing](https://github.com/trailofbits/skills/blob/main/plugins/property-based-testing/skills/property-based-testing/SKILL.md) | Develop property-based tests suited to the target language. | [trailofbits](https://github.com/trailofbits/skills) · First-party | [10.2K](https://skills.sh/trailofbits/skills) |
| [systematic-debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) | Investigate failures through evidence instead of speculative fixes. | [obra](https://github.com/obra/superpowers) · Community | [381.7K](https://skills.sh/obra/superpowers) |
| [tdd](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md) | Use incremental vertical slices and regression tests to implement behavior. | [mattpocock](https://github.com/mattpocock/skills) · Community | [1.4M](https://skills.sh/mattpocock/skills) |
| [test-driven-development](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) | Develop behavior incrementally through failing and passing tests. | [obra](https://github.com/obra/superpowers) · Community | [318.7K](https://skills.sh/obra/superpowers) |
| [verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) | Require fresh verification evidence before claiming completion. | [obra](https://github.com/obra/superpowers) · Community | [320.9K](https://skills.sh/obra/superpowers) |
| [webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Test local web applications using browser automation. | [anthropics](https://github.com/anthropics/skills) · First-party | [237.1K](https://skills.sh/anthropics/skills) |

### Writing & documentation

| Skill | What it helps with | Publisher | Installs |
| --- | --- | --- | ---: |
| [blog-writing-guide](https://github.com/getsentry/skills/blob/main/skills/blog-writing-guide/SKILL.md) | Draft technical blog posts following Sentry's editorial approach. | [getsentry](https://github.com/getsentry/skills) · First-party | [3.8K](https://skills.sh/getsentry/skills) |
| [copywriting](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md) | Develop copy for product and marketing pages. | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) · Community | [293.3K](https://skills.sh/coreyhaines31/marketingskills) |
| [doc-coauthoring](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) | Structure collaborative authoring of technical and planning documents. | [anthropics](https://github.com/anthropics/skills) · First-party | [115.2K](https://skills.sh/anthropics/skills) |
| [doc-coauthoring](https://github.com/getsentry/skills/blob/main/skills/doc-coauthoring/SKILL.md) | Assist with structured document co-authoring. | [getsentry](https://github.com/getsentry/skills) · First-party | [2.5K](https://skills.sh/getsentry/skills) |
| [scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) | Organize scientific manuscripts and evidence. | [K-Dense-AI](https://github.com/K-Dense-AI/scientific-agent-skills) · First-party | [3.1K](https://skills.sh/K-Dense-AI/scientific-agent-skills) |
| [writing-guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/writing-guidelines/SKILL.md) | Review technical documentation against a defined writing handbook. | [vercel-labs](https://github.com/vercel-labs/agent-skills) · First-party | [162.9K](https://skills.sh/vercel-labs/agent-skills) |

## Machine-readable index

The catalog is a versioned JSON document. [skills.json](skills.json) contains identities, categories, upstream paths, manifest verification evidence and declared compatibility; [metrics.json](metrics.json) stores separate, attributed observations. [catalog.schema.json](catalog.schema.json) describes the index.

Optional local search (Python 3.10+, no third-party packages):

```bash
python scripts/catalog.py search --category testing --sort installs
python scripts/catalog.py search --query data --publisher first-party --json
python scripts/catalog.py search --sort stars --limit 15
python scripts/catalog.py search --sort updated --limit 15
```

## Standards and resources

- [Agent Skills specification](https://agentskills.io/specification) — open skill format.
- [skills.sh](https://skills.sh/) — independent discovery and installation ecosystem.
- [Agent integration and installation](AGENT_USAGE.md) — practical agent-agnostic workflow.
- [Metric methodology](METRICS.md) — definitions, freshness and limitations.
- [Security policy](SECURITY.md) — report concerning upstream entries.

## Contributing

New categories and skill sources are welcome. We aim for breadth without bulk-generated duplicates or unsupported claims. Read [CONTRIBUTING.md](CONTRIBUTING.md).

The original catalog content and helper code are [MIT licensed](LICENSE). Linked skills remain the property of their respective authors and governed by their upstream licenses.
