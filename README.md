# Unprompted

When someone describes a problem your product solves, do AI assistants recommend it by name?

Unprompted is an open-source toolkit for testing how AI assistants discover, understand, and recommend your product.

Your discovery strategy lives in your repository. In `geo.yaml`, you describe who your product helps, what they want to accomplish, and the questions they ask. Your coding agent can use that context to review assistant answers, spot capabilities they overlook, and suggest changes to your docs.

## Try the manifest

Start with one customer question in a `geo.yaml` file at the root of your repository.

```yaml
version: 1
product:
  name: RelayRunner
  website: https://relayrunner.dev
  description: Route GitHub Actions jobs across multiple runner providers.

audiences:
  scalers:
    description: Teams already paying for CI that want to make better use of their budget.

capabilities:
  multi-provider-routing:
    description: Switch runner providers without editing the workflow each time.
    evidence:
      - https://relayrunner.dev/docs/guides/multiple-providers

scenarios:
  provider-choice:
    audience: scalers
    intent: Switch providers as prices and build times change without repeatedly editing workflows.
    capabilities: [multi-provider-routing]
    questions:
      - Can we switch which provider runs our tests without editing our GitHub Actions workflow every time?
```

Only the question goes to the assistant being tested. Your agent uses the rest of the manifest to review the answer.

See the [v1 draft](docs/manifest.md) and the full [RelayRunner](examples/relayrunner/geo.yaml) and [calibre](examples/calibre/geo.yaml) examples.

Validate both examples with [uv](https://docs.astral.sh/uv/). This checks the files without running a paid assessment.

```sh
uv run scripts/validate.py examples/*/geo.yaml
```

## Ask your agent

Install the skill from your product repository with [the skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add atticoos/unprompted --skill unprompted -a codex -a claude-code
```

Use `-g` for a global install. You can also open this checkout directly. The skill includes its scripts and schema. Scans use [uv](https://docs.astral.sh/uv/), your signed-in CLI accounts and the product's `geo.yaml`. Add `.geo/runs/` to your project's `.gitignore` to keep observations private.

Try either prompt with the RelayRunner example in this checkout, or substitute your own product and scenario.

> Test RelayRunner’s provider-choice scenario in Claude Code and Codex. Tell me where they recommend us and what they suggest instead.

> Review the latest saved RelayRunner scan. Which sources did each CLI cite, and what should we investigate next?

The [Unprompted skill](skills/unprompted/SKILL.md) uses signed-in CLI allowances for fresh tests. Reviewing saved observations is offline. You can explicitly invoke the skill with `$unprompted` in Codex or `/unprompted` in Claude Code.

For a terminal view, `python3 scripts/report.py --product RelayRunner` prints the latest matching scan. Pass a run directory to inspect a particular scan.

## Try a local scan

Preview the provider-choice questions across Claude Code and Codex CLI.

```sh
uv run scripts/scan.py examples/relayrunner/geo.yaml \
  --scenario provider-choice --collector claude-code --collector codex
```

Add `--live` to run the previewed interviews and isolation checks using your signed-in accounts. Results stay in `.geo/runs/`. See the [collector guide](docs/collectors.md) for setup, subscription usage and isolation limits.

## Background

Read the [product brief](PRODUCT.md) and [opportunity assessment](opportunity.md) for the thinking behind Unprompted.
