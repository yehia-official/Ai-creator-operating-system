# The 40 Modules

### Triggers & Init
1. **Daily Scheduler** — fires the whole pipeline daily (default 06:00, cron-configurable)
2. **Manual Trigger** — run on demand for testing
3. **Webhook Trigger** — kick off a run from an external system (returns an immediate ack via Respond to Webhook)

### Data Collection
4. **Reddit Trend Collector** — top daily posts from your chosen subreddits
5. **GitHub Trending Collector** — repos created in the last 7 days, sorted by stars
6. **Google News Collector** — RSS search for your topic
7. **RSS Feed Collector** — loops over any list of feed URLs you provide
8. **Product Hunt Collector** — top-voted launches via the Product Hunt GraphQL API
9. **Hacker News Collector** — top stories, fetched in batches
10. **YouTube Research Collector** — recent high-view videos on your topic
11. **Website Scraper** — pulls headlines from arbitrary target pages
12. **Transcript Downloader** — fetches a video transcript from your transcript service

### Processing & Analysis
13. **Duplicate Remover** — dedupes by title across all 9 sources
14. **Trend Analyzer** — computes a raw viral score from engagement signals
15. **AI Trend Ranking** — LLM ranks opportunities by score/competition, with automatic fallback model on failure
16. **Competitor Analyzer** — derives a competition level per trend
17. **Keyword Extractor** — pulls candidate keywords from title/reasoning
18. **SEO Analyzer** — estimates SEO difficulty and projected views

Then: **Sort → Limit (Top 10) → Filter (opportunity threshold) → Select Top Trend** narrows everything down to the single best idea of the day.

### AI Content Generation (all run in parallel on the winning trend)
19. **YouTube Script Generator**
20. **Thumbnail Prompt Generator**
21. **YouTube Description Generator**
22. **Title Generator**
23. **LinkedIn Post Generator**
24. **Facebook Post Generator**
25. **Instagram Caption Generator**
26. **Twitter Thread Generator**
27. **Email Newsletter Generator**

Every generator uses a strict JSON-schema system prompt and validates/retries automatically.

### Storage (all run in parallel, independent of each other)
28. **Notion Storage**
29. **Google Sheets Storage**
30. **Google Drive Backup**
31. **Supabase Storage**
32. **Airtable Storage**
33. **PostgreSQL Storage**

### Reporting & Monitoring
34. **Daily HTML Email Report** — the day's opportunity + content preview, emailed
35. **Error Notification Email** — fired by a workflow-wide Error Trigger on any node failure
36. **Analytics Generator** — run-level metrics (items scanned, top score, etc.)
37. **Dashboard Generator** — prepares a row for your own dashboard/sheet
38. **Performance Logger** — execution metadata for debugging
39. **Workflow Health Monitor** — polls n8n's own API for recent failed executions and re-triggers the error email if any are found
40. **CEO Daily Summary** — a one-paragraph executive summary, emailed separately from the full report

## Design notes

- **Error handling** is applied at the node level (`retryOnFail`, `maxTries`, `waitBetweenTries`, `continueOnFail`) rather than a manual IF-node after every single call — this is the standard n8n-recommended pattern and keeps the graph readable while still giving you retries + graceful degradation everywhere.
- **AI Trend Ranking** is the one place with an explicit IF-based fallback, since a ranking failure would otherwise silently kill the whole run.
- Content generation intentionally focuses on the **single best opportunity per day** rather than generating 9 content packs for 10 trends — this keeps API costs sane and matches how most solo creators/teams actually work (one great piece a day beats ten mediocre ones).
