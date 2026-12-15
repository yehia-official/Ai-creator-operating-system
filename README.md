<div align="center">
 
<img width="1800" height="665" alt="AI Creator Operating System workflow architecture" src="https://github.com/user-attachments/assets/3444370a-bae7-4397-8df6-b1cd7c89f06f" />
 
# 🤖 AI Creator Operating System

**A single, self-hosted n8n workflow that finds today's best content opportunity, writes a full 9-format content pack about it, stores it everywhere, and reports back to you — automatically, every day.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![n8n](https://img.shields.io/badge/built%20for-n8n-FF6D5A?logo=n8n&logoColor=white)](https://n8n.io)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-blue.svg)](CONTRIBUTING.md)
[![Workflow validation](https://github.com/yehia-official/Ai-creator-operating-system/actions/workflows/validate-json.yml/badge.svg)](https://github.com/yehia-official/Ai-creator-operating-system/actions/workflows/validate-json.yml)

</div>

---

## What it does

Every morning (or whenever you trigger it), this workflow runs a full content pipeline with **zero manual work**:

```
 COLLECT  →  ANALYZE & RANK  →  GENERATE CONTENT  →  STORE  →  REPORT
```

1. **Collects** raw signal from 9 sources: Reddit, GitHub Trending, Google News, RSS feeds, Product Hunt, Hacker News, YouTube, arbitrary websites, and video transcripts.
2. **Deduplicates & scores** everything, then asks an LLM to rank opportunities by viral potential vs. competition — with an **automatic fallback model** if the primary AI call fails.
3. **Generates a full content pack** for the single best opportunity of the day: a YouTube script, title options, description, thumbnail prompt, LinkedIn/Facebook/Instagram/Twitter posts, and a newsletter section — all in parallel.
4. **Saves everything** to Notion, Google Sheets, Google Drive, Supabase, Airtable, and PostgreSQL at once (any one destination failing never blocks the others).
5. **Reports back**: a daily HTML email with the day's opportunity, a CEO/founder summary email, analytics logging, and a self-monitoring check that emails you the moment anything breaks.

## Why this exists

Built for solo creators, content teams, and educators who want a repeatable "idea → published-ready content" system instead of doing trend research and copywriting by hand every day.

## Architecture

```mermaid
flowchart LR
    subgraph Triggers
        A1[Manual Trigger]
        A2[Daily Scheduler]
        A3[Webhook Trigger]
    end
    subgraph Collect ["9 Collectors"]
        B1[Reddit / GitHub / Google News]
        B2[RSS / Product Hunt / Hacker News]
        B3[YouTube / Website / Transcripts]
    end
    subgraph Analyze
        C1[Dedupe → Trend Score]
        C2[AI Ranking + Fallback Model]
        C3[Competitor / Keyword / SEO]
    end
    subgraph Generate ["9 AI Generators"]
        D1[Script, Title, Description, Thumbnail]
        D2[LinkedIn, FB, IG, Twitter, Newsletter]
    end
    subgraph Store ["6 Destinations"]
        E1[Notion, Sheets, Drive]
        E2[Supabase, Airtable, Postgres]
    end
    subgraph Report
        F1[Daily Email Report]
        F2[CEO Summary + Health Monitor]
    end

    Triggers --> Collect --> Analyze --> Generate --> Store --> Report
```

## 📦 What's in this repo

```
ai-creator-operating-system/
├── .env.example
├── docker-compose.yml
├── .github/
│   └── workflows/
│       └── validate-json.yml      ← automated workflow checks
├── scripts/
│   └── validate_workflow.py       ← validate the exported n8n graph
├── workflow/
│   └── ai-creator-operating-system.json   ← import this into n8n
├── docs/
│   ├── SETUP.md          ← workflow credentials and configuration
│   ├── DOCKER.md         ← persistent local n8n setup
│   └── MODULES.md        ← what every one of the 40 modules does
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 🚀 Quick start

1. Open your n8n instance → **Workflows → Import from File**
2. Select `workflow/ai-creator-operating-system.json`
3. Follow **[docs/SETUP.md](docs/SETUP.md)** to create the required credentials (OpenAI, Claude, Notion, Google Sheets, etc.) and replace the 3 placeholder IDs (Notion database, Google Sheet, Airtable base)
4. Activate the workflow, or hit **Manual Trigger** to test a single run

## Run n8n locally with Docker\n\nA Docker Compose configuration is included for a persistent local n8n instance. Start with [docs/DOCKER.md](docs/DOCKER.md). The container setup does not automatically import, configure, or activate the workflow; follow the import and credential steps in [docs/SETUP.md](docs/SETUP.md) after n8n is running.\n\n## 🧩 The 40 modules

See **[docs/MODULES.md](docs/MODULES.md)** for the full breakdown. High level:

| Layer | Modules |
|---|---|
| Triggers | Manual, Daily Scheduler, Webhook |
| Collection | Reddit, GitHub Trending, Google News, RSS, Product Hunt, Hacker News, YouTube, Website Scraper, Transcript Downloader |
| Analysis | Duplicate Remover, Trend Analyzer, AI Trend Ranking, Competitor Analyzer, Keyword Extractor, SEO Analyzer |
| Content | YouTube Script, Thumbnail Prompt, Description, Title, LinkedIn, Facebook, Instagram, Twitter Thread, Newsletter |
| Storage | Notion, Google Sheets, Google Drive, Supabase, Airtable, PostgreSQL |
| Reporting | Daily HTML Report, Error Notification, Analytics, Dashboard, Performance Logger, Health Monitor, CEO Summary |

## ⚙️ Requirements

- A self-hosted or cloud [n8n](https://n8n.io) instance (v1.x+)
- API keys/accounts for whichever services you want active: OpenAI, Anthropic (Claude), Notion, Google (Sheets + Drive), Supabase, Airtable, PostgreSQL, an SMTP account
- You don't need *all* of them — disconnect/delete any storage or AI branch you don't want to use

## ✅ Automated validation

The repository includes a dependency-free Python check that validates the exported workflow before it is merged. It checks JSON syntax, required trigger types, node IDs and names, code-node content, credential references, and every connection's source and destination.

Run it locally:

```bash
python3 scripts/validate_workflow.py
```

GitHub Actions runs the same check when the workflow export, validator, or CI configuration changes. This catches broken workflow references; it does **not** replace importing the workflow into n8n and testing it with your own credentials.

## 🛠 Built with

Designed and engineered by **Yehia Mohammed** — Software Engineer & AI Product Builder.

## 📄 License

MIT — free to use, modify, and redistribute. See [LICENSE](LICENSE).

## 🤝 Contributing

Issues and PRs welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

---

<div align="center">
<sub>استمتع بالرحلة 🚀</sub>
</div>
