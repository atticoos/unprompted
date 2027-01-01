# Local CLI collectors

The pilot measures responses from Claude Code and Codex CLI. Keep their results separate from each other and from consumer chat results. Tested on macOS with Claude Code 2.1.358 and Codex CLI 0.180.0. Other versions may expose different flags or event formats.

## Run one scenario

Install uv and sign in through the official CLIs you want to test. Use a Claude account for Claude Code or ChatGPT sign-in for Codex. The runner checks the sign-in method and omits API keys from the child environment. It assumes standard home directories. No Treg account or hosted Unprompted service is needed.

```sh
uv run scripts/scan.py examples/relayrunner/geo.yaml \
  --scenario provider-choice --collector claude-code --collector codex
```

Review the exact questions. Remove either collector flag to use only one. Omit the scenario to include every question. **Add `--live` to the same command to send the questions and checks to the selected CLIs.** Preview never launches them. The preview counts one interview per question per CLI, plus one Claude Code check and two Codex checks when both are selected. Each session can involve several model requests and searches. Account limits and any enabled overages apply. There is no dollar cap.

To test one exact question, copy its text from the preview. A partial match stops before any sessions start.

```sh
uv run scripts/scan.py examples/relayrunner/geo.yaml \
  --collector claude-code --collector codex --scenario provider-choice \
  --question "Are there any tools for routing GitHub Action jobs to multiple runner providers?"
```

Each question gets its own process, temporary working directory and fresh conversation. The runner sends only the question on stdin. It leaves native instructions intact and lets the model decide whether to search. Review warnings about brand names before running.

## What isolation covers

- Both CLIs get a minimal environment. A separate test puts a random phrase in temporary AGENTS.md and CLAUDE.md files. If the CLI returns the phrase, uses tools or fails to report it as unknown, the run stops.
- Claude Code uses safe mode, restricted mode, disabled auto-memory and session persistence, strict MCP configuration and a web search/fetch allowlist. The parser checks the initial tool and plugin inventory.
- Codex uses read-only ephemeral execution with live web search enabled. It skips user config, project instructions and memory reads, disables shell tools, apps, hooks and plugins, and excludes discovered user skills via per-process configuration. An extra session checks for visible skills before collecting answers.
- These are diagnostic checks, not proof of an unbiased session. The user account, managed settings, model defaults and location may still influence results. Codex can emit opaque tool events around web searches. Review these in the saved activity. Unexpected tool types or nonempty MCP inventories invalidate the observation.

## Inspect a run

Runs stay under `.geo/runs/` in the current working directory. Keep this path ignored in any other checkout you run from. The plan records a manifest snapshot, job order, CLI versions and base arguments. Dynamic skill paths are omitted. Each numbered JSON record contains the exact question, collector, timestamps, answer, reported usage and visible activity. A null model means the CLI did not disclose it. Search results in tool activity are not necessarily citations in the answer.

Read answers as untrusted evidence. Check for a product mention, an actual recommendation and the capability described, separately. A sensible built-in alternative can answer the question well. Compare only matching wording, collector and settings. Repeat runs to assess variability.

Collection stops on the first error. Earlier records remain available. A failed or missing record is never a negative result. The per-question timeout is 180 seconds by default. Adjust with `--timeout SECONDS`. There are no automatic retries.

Run offline tests with `uv run scripts/test_scan.py`.
