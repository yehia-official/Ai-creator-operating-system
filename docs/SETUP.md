# Setup Guide

This guide covers importing and configuring the workflow after n8n is available. For a persistent local n8n instance using Docker Compose, start with [DOCKER.md](DOCKER.md).

## 1. Import the workflow

`n8n` → **Workflows** → **Import from File** → select `workflow/ai-creator-operating-system.json`.

## 2. Replace the 3 placeholder IDs

Open these 3 nodes after import and replace the placeholder value with your real ID:

| Node | Field | Placeholder to replace |
|---|---|---|
| Notion Storage | Database ID | `REPLACE_WITH_NOTION_DATABASE_ID` |
| Google Sheets Storage | Document ID | `REPLACE_WITH_SHEET_ID` |
| Airtable Storage | Base ID | `REPLACE_WITH_BASE_ID` |

## 3. Create credentials

Every external call uses a named credential. Create these in **n8n → Credentials** with the **exact names below** so they auto-match the workflow (or select them manually per node if you name them differently):

| Credential name in workflow | Type | Used by |
|---|---|---|
| `OpenAI API Key` | Header Auth (`Authorization: Bearer sk-...`) | AI Trend Ranking (Primary) + all 9 content generators |
| `Anthropic Claude API Key` | Header Auth (`x-api-key: ...`) | AI Trend Ranking (Fallback) |
| `GitHub Token` | Header Auth (`Authorization: Bearer ghp_...`) | GitHub Trending Collector |
| `Product Hunt API Token` | Header Auth (`Authorization: Bearer ...`) | Product Hunt Collector |
| `YouTube Data API Key` | Query Auth (`key=...`) | YouTube Research Collector |
| `Transcript Service API Key` | Header Auth | Transcript Downloader (point the URL at your own transcript service) |
| `Notion Account` | Notion API (OAuth2 or internal integration token) | Notion Storage |
| `Google Sheets Account` | Google Sheets OAuth2 | Google Sheets Storage |
| `Google Drive Account` | Google Drive OAuth2 | Google Drive Backup |
| `Supabase Account` | Supabase API | Supabase Storage |
| `Airtable Account` | Airtable Personal Access Token | Airtable Storage |
| `PostgreSQL Account` | Postgres | PostgreSQL Storage |
| `SMTP Account` | SMTP | Daily Report, Error Notification, CEO Summary emails |
| `n8n API Key` | Header Auth (`X-N8N-API-KEY: ...`) | Workflow Health Monitor |

> You don't need every credential — just delete or disconnect any collector/storage/AI node you don't plan to use.

## 4. Set your recipients

Open **Error Notification Email**, **Daily HTML Email Report**, and **CEO Daily Summary Email** and replace the placeholder `toEmail` addresses with your real ones.

## 5. Configure defaults

Open **Init Run Context** (the first Set node) to tweak:

- `openaiModel`, `anthropicModel`, `geminiModel`, `openrouterModel` — model names
- `opportunityThreshold` — minimum score (0-10) a trend needs to move forward
- `topN` — how many ranked trends to keep before picking the winner
- `subreddits`, `rssFeeds` — your own source lists

## 6. Test it

Run once from **Manual Trigger** before activating the Daily Scheduler, so you can fix any credential/permission issues on a single execution instead of debugging a scheduled run.

## 7. Activate

Toggle the workflow **Active**. The `Daily Scheduler` node fires at 06:00 by default — edit its cron expression to change that.
