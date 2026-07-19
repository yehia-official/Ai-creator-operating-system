# Contributing

Contributions are welcome! A few ways to help:

- **New collector modules** (e.g. TikTok, X/Twitter trends, Substack) — add a new HTTP/RSS node in the collection layer and wire it into `Merge All Sources` (bump `numberInputs`).
- **New storage destinations** — same pattern in the storage layer, wire into `Merge Storage Results`.
- **New content formats** — add a generator node after `Select Top Trend` and wire it into `Combine Content Pack`.
- **Bug fixes** — open an issue describing the n8n version and the node that failed, with the error message.

## Guidelines

1. Keep node names descriptive and unique (connections in n8n are keyed by name).
2. Every external HTTP/service call should set `retryOnFail`, `maxTries`, `waitBetweenTries`, and `onError: "continueRegularOutput"` so one failing branch never kills the whole run.
3. Don't hardcode API keys — always reference a named credential.
4. If you change the JSON directly, validate it before opening a PR:

```bash
python3 -c "import json; json.load(open('workflow/ai-creator-operating-system.json'))" && echo "valid JSON"
```

5. Update `docs/MODULES.md` if you add or rename a module.
