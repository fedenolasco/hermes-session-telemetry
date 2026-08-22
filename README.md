# Hermes Session Telemetry

Observer-only Hermes plugin for local session lifecycle metadata.

## Install

```bash
hermes plugins install fedenolasco/hermes-session-telemetry --enable
hermes plugins doctor hermes-session-telemetry
```

Restart the relevant Hermes process after installation. Use the service manager for system-managed gateways or `hermes gateway restart` for user-managed gateways.

## Hooks

The plugin registers Hermes lifecycle hooks with keyword payloads (`**kwargs`), matching the current plugin contract. `on_session_start`, `on_session_end`, `on_session_finalize`, `on_session_reset`, and `on_skill_lifecycle`. These are the plugin equivalents for session lifecycle observation.

## Output and privacy

Writes owner-only append-only JSONL to `~/.local/state/hermes/session-telemetry.jsonl`, configurable with `HERMES_SESSION_TELEMETRY_PATH`. Records profile, event, timestamps, session/platform/chat metadata, and lifecycle counters. It never records message content, prompts, responses, tool arguments/results, credentials, or secrets.

The plugin is local-only, observer-only, non-authoritative, and fail-open. Hook or file-write errors never interrupt Hermes.

## Profile resolution

`~/.hermes` is reported as `default`; `~/.hermes/profiles/<profile>` is reported as `<profile>`.

## License

MIT.
