# Run n8n with Docker Compose

This repository includes a small Docker Compose setup for running a persistent, local n8n instance. It provides the n8n runtime only; it does not automatically import or activate the AI Creator workflow.

## Requirements

- Docker Engine with the Compose plugin
- OpenSSL (to generate an encryption key)

## 1. Create your local environment file

From the repository root:

```bash
cp .env.example .env
```

Generate an encryption key:

```bash
openssl rand -hex 32
```

Replace the `N8N_ENCRYPTION_KEY` placeholder in `.env` with the generated value. Keep this key private and persistent: n8n uses it to encrypt stored credentials. Do not commit `.env` or share the key.

## 2. Start n8n

```bash
docker compose up -d
docker compose logs -f n8n
```

Open [http://localhost:5678](http://localhost:5678) and complete the initial n8n owner-account setup.

The Compose file stores n8n configuration and credentials in the named `n8n_data` volume, so they survive container recreation.

## 3. Import the workflow

In n8n, choose **Workflows → Import from File** and select:

`workflow/ai-creator-operating-system.json`

Then follow [SETUP.md](SETUP.md) to configure credentials, replace the Notion / Google Sheets / Airtable placeholder IDs, set recipient addresses, and run a manual test before enabling the schedule.

## Configuration

Adjust these values in `.env` when needed:

| Variable | Purpose |
|---|---|
| `N8N_IMAGE` | n8n container image. Pin an explicit version for repeatable production deployments instead of using `latest`. |
| `N8N_PORT` | Host port mapped to the n8n web interface. |
| `N8N_HOST` | Public hostname used by n8n when generating URLs. |
| `N8N_PROTOCOL` | `http` for local testing; use `https` behind a correctly configured TLS reverse proxy. |
| `N8N_EDITOR_BASE_URL` | URL used for the editor. Set it to the public HTTPS URL for a reverse-proxy deployment. |
| `WEBHOOK_URL` | Base URL n8n should use when generating webhook URLs. |
| `GENERIC_TIMEZONE` | Timezone used by scheduled workflow nodes and the container. |
| `N8N_ENCRYPTION_KEY` | Persistent key used to encrypt stored credentials. |
| `N8N_SECURE_COOKIE` | Keep `false` for local HTTP only; set `true` when using HTTPS. |

For a public deployment, configure a TLS reverse proxy, use HTTPS URLs for both `N8N_EDITOR_BASE_URL` and `WEBHOOK_URL`, set `N8N_SECURE_COOKIE=true`, restrict access to the editor, and follow n8n's security guidance. Do not expose an unauthenticated n8n instance directly to the public internet.

## Useful commands

```bash
# Check container status
docker compose ps

# Follow logs
docker compose logs -f n8n

# Stop the container (keeps the named volume)
docker compose down

# Recreate the container after changing the Compose configuration
docker compose up -d
```

Avoid `docker compose down -v` unless you intentionally want to delete the persisted n8n data volume, including locally stored credentials.
