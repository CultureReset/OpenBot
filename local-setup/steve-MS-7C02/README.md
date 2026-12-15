# OpenBot local setup on steve-MS-7C02 (2026-12-14)

This branch is the OpenBot source that actually runs on the desktop, plus the local patch applied to it.

- Source: `~/_work/upstream/OpenBot-src`, a worktree of `~/_work/upstream/OpenBot` (clone of CopilotKit/OpenBot)
  at `6d1919a3b` (Nov 13, 2026), the last revision that still has the MIT server source. Current upstream `main`
  ships the server only as a Docker image.
- Local patch (uncommitted on the desktop, committed here): `server/src/config.ts` and `server/src/copilot.ts`.
  With no CopilotKit Intelligence settings, the server starts in a `local` mode on the open-source CopilotKit SSE
  runtime with in-memory threads, so no CopilotKit account or key is needed.
  - `openbot-local-only.patch`: the same change as a patch.
  - `patch_config.py`, `patch_copilot.py`: the scripts that made the change.
- Model: local llama-swap model `fast` through `OPENAI_BASE_URL=http://127.0.0.1:8080/v1`, `BOT_MODEL=fast`.
- Database: private user-space PostgreSQL 16 at `~/_work/open-agents-20261214/openbot-pg`, 127.0.0.1:5446.
- Runs at http://127.0.0.1:3011 (API server only; started by hand, no service).
- Start: `cd ~/_work/upstream/OpenBot-src/server && bun --env-file=../.env.local-openbot src/index.ts`
- `env.local-openbot.keys` lists the setting names only; values are hidden. The real `.env.local-openbot` is not committed.

## Paperclip

Paperclip agent **OpenBot** (`process` adapter, reports to Lead) runs
`~/node-infra/paperclip-agents/open-agents/open-agent-run.py openbot`, which sends the assigned issue to
`/api/copilotkit` on port 3011. That glue and its proofs are in CultureReset/node-infra draft PR #44
(`paperclip/open-agents-20261214`).

## Relation to this repo's main

`main` here is an older fork point (upstream `50c4bc5`, 2026-09-22) with its own local-mode change (`506c6f9`,
2026-11-12). This branch is the newer source revision used on the desktop. Nothing is merged.
