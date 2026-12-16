<div align="center">

# AI Creator Operating System

### A research-to-content pipeline you can run, inspect, and own in n8n.

**Turn a daily stream of ideas into one researched opportunity, a multi-channel content pack, connected storage, and operational reporting.**

[![n8n](https://img.shields.io/badge/Powered%20by-n8n-EA4B71?logo=n8n&logoColor=white)](https://n8n.io/)
[![Workflow validation](https://github.com/yehia-official/Ai-creator-operating-system/actions/workflows/validate-json.yml/badge.svg)](https://github.com/yehia-official/Ai-creator-operating-system/actions/workflows/validate-json.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f.svg)](LICENSE)
[![40 modules](https://img.shields.io/badge/Workflow%20modules-40-6c63ff)](docs/MODULES.md)

[See the pipeline](#-the-system-at-a-glance) · [Import it](#-get-it-running) · [Configure it](docs/SETUP.md) · [All 40 modules](docs/MODULES.md)

</div>

---

## 
<p align="center">
  <img src="assets/readme-hero.svg" alt="AI Creator Operating System pipeline" width="100%" />
</p>

The problem: content work is a pipeline, not a prompt.

Creators and content teams often repeat the same manual loop: scan sources, decide what matters, research competitors, write for several channels, copy the outputs into different tools, and then check whether the automation itself has failed.

This project packages that loop as a **self-hosted n8n workflow**. It collects signals from multiple sources, ranks opportunities, selects one topic, generates a content pack, fans the results out to storage destinations, and sends operational reports.

It is a configurable workflow template — not a hosted SaaS product and not a promise of fully hands-off publishing. You connect the services you choose, configure credentials and IDs, test the run, and decide which branches to activate.

## ✦ The system at a glance

<p align="center">
  <img src="https://github.com/user-attachments/assets/3444370a-bae7-4397-8df6-b1cd7c89f06f" alt="AI Creator Operating System workflow architecture" width="100%" />
</p>

```mermaid
flowchart LR
    A["Trigger<br/>Daily · Manual · Webhook"] --> B["Collect<br/>9 research sources"]
    B --> C["Prepare signals<br/>Deduplicate · Score"]
    C --> D["Rank<br/>AI + fallback model"]
    D --> E["Select<br/>One opportunity"]
    E --> F["Generate<br/>9 content formats"]
    F --> G["Store<br/>6 destinations"]
    G --> H["Report<br/>Daily · CEO · Health"]
```

The workflow is organized around a deliberate choice: it narrows the research pool to the **single best opportunity for the run**, rather than generating dozens of complete content packs. That keeps the pipeline focused and gives teams a clear review point before publishing.

## Inside the 40 documented modules

| Stage | Modules | What happens |
| --- | ---: | --- |
| **Entry triggers** | 3 | Daily schedule, manual run, and webhook entry |
| **Research collection** | 9 | Reddit, GitHub Trending, Google News, RSS, Product Hunt, Hacker News, YouTube, websites, and transcripts |
| **Analysis & selection** | 6 | Deduplication, trend scoring, AI ranking with fallback, competitor analysis, keyword extraction, and SEO analysis |
| **Content generation** | 9 | Script, titles, description, thumbnail prompt, LinkedIn, Facebook, Instagram, X/Twitter thread, and newsletter |
| **Storage** | 6 | Notion, Google Sheets, Google Drive, Supabase, Airtable, and PostgreSQL |
| **Reporting & monitoring** | 7 | Daily report, error notification, analytics, dashboard data, performance log, health monitor, and CEO summary |

The 40-module count follows the [module-by-module reference](docs/MODULES.md). The exported workflow currently contains **64 executable n8n nodes plus 6 sticky-note annotations**; orchestration, routing, and helper nodes are grouped into the 40 documented modules, so the module count is not the raw node count.

### Research and decision flow

```mermaid
flowchart TD
    A["9 source collectors"] --> B["Normalize and deduplicate"]
    B --> C["Engagement / trend signals"]
    C --> D["AI opportunity ranking"]
    D -->|Primary model fails| E["Fallback model"]
    D --> F["Ranked opportunities"]
    E --> F
    F --> G["Threshold + top-N filtering"]
    G --> H["One selected topic"]
```

### Content and delivery fan-out

```mermaid
flowchart TB
    A["Selected opportunity"] --> B["9 parallel content generators"]
    B --> C["Content pack"]
    C --> D1["Notion"]
    C --> D2["Google Sheets"]
    C --> D3["Google Drive"]
    C --> D4["Supabase"]
    C --> D5["Airtable"]
    C --> D6["PostgreSQL"]
    C --> E["HTML report + CEO summary"]
```

Storage branches are designed to run independently, so one destination can fail without automatically blocking the others. Your n8n execution history remains the place to inspect the actual result of each run.

## What you get from a run

**Research:** collected source items, deduplicated signals, trend scores, ranking rationale, competitor context, and keyword/SEO estimates.

**A content pack:** a YouTube script, title options, description, thumbnail prompt, LinkedIn post, Facebook post, Instagram caption, X/Twitter thread, and newsletter section.

**Operations:** destination writes, run analytics, performance metadata, daily email, CEO summary, and workflow error/health notifications.

Outputs are generated drafts. Review facts, sources, brand voice, rights, and platform requirements before publishing.

## 🚀 Get it running

### Prerequisites

- An n8n v1.x instance (self-hosted or cloud).
- API credentials for the collectors, AI providers, storage destinations, and mail services you intend to use.
- The required database/document IDs for any storage branch you enable.
- A transcript service endpoint and credential if you use the transcript collector.

### 1. Import the workflow

In n8n, open **Workflows → Import from File** and select:

```text
workflow/ai-creator-operating-system.json
```

### 2. Configure the three placeholder IDs

Replace the placeholders in these nodes with your own identifiers:

| Node | Field |
| --- | --- |
| Notion Storage | Database ID |
| Google Sheets Storage | Document ID |
| Airtable Storage | Base ID |

### 3. Add credentials

The workflow expects named credentials for its integrations. The setup guide lists the exact names and types for OpenAI, Anthropic, GitHub, Product Hunt, YouTube, transcript service, Notion, Google Sheets/Drive, Supabase, Airtable, PostgreSQL, SMTP, and the n8n API.

You do **not** need every integration. Remove or disconnect collectors, AI branches, storage destinations, or reports you will not use, and create credentials only for the branches you keep.

### 4. Configure the run

Open **Init Run Context** to adjust model names, opportunity threshold, top-N selection, subreddit lists, RSS feeds, and other defaults. Update the recipient addresses in the email nodes.

### 5. Test before scheduling

Run the workflow with **Manual Trigger** first. Verify credentials, permissions, source responses, generated output, storage writes, and report recipients. Only then activate the Daily Scheduler.

The schedule defaults to **06:00 in the timezone configured for your n8n workflow/instance**. Change the cron expression and timezone to match your operating hours.

For a persistent local n8n instance, follow [the Docker guide](docs/DOCKER.md). Docker Compose starts n8n; it does not automatically import, credential, configure, or activate this workflow.

## Configuration references

- [Setup guide](docs/SETUP.md) — credential names, placeholder IDs, recipients, and run settings.
- [Docker guide](docs/DOCKER.md) — persistent local n8n environment.
- [Module reference](docs/MODULES.md) — detailed explanation of all 40 modules.
- [Workflow export](workflow/ai-creator-operating-system.json) — importable n8n JSON.

## Reliability and testing

The repository includes a dependency-free Python validator for the exported workflow. It checks:

- JSON syntax and the workflow root.
- Required trigger types.
- Node names, IDs, types, parameters, and Code node content.
- Credential reference shapes.
- Duplicate node names and IDs.
- Connection sources, destinations, types, and target indexes.

Run it locally:

```bash
python3 scripts/validate_workflow.py
```

GitHub Actions runs the same structural validation when relevant workflow, validator, or CI files change.

**Important:** this test validates the exported workflow's structure. It does not connect to your services, validate your credentials, prove that APIs are available, or execute an n8n run. Test the imported workflow in your own n8n environment with safe data.

## Security and operational notes

- Store API keys in n8n Credentials, not in workflow parameters or committed files.
- Use least-privilege credentials for each integration.
- Treat research and generated content as untrusted input until reviewed.
- Avoid sending customer, confidential, or regulated data to external models or storage providers unless your policies permit it.
- Configure SMTP recipients and the n8n API access intentionally.
- Monitor provider quotas, rate limits, and API changes; a connector can change independently of this workflow.

## Contributing

Focused improvements, sanitized bug reports, and additional workflow-validation fixtures are welcome. Please open an issue with the n8n version, the affected node/branch, and redacted diagnostic context. Never attach credentials or production workflow exports containing sensitive data.

## License

MIT — see [LICENSE](LICENSE).

---

<div align="center">

**One focused opportunity. Nine useful formats. A workflow your team can inspect and own.**

Built by [Yehia Mohammed](https://github.com/yehia-official) · Software Engineer & AI Product Builder

</div>
