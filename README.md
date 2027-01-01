# AI discovery for product teams

An open-source project exploring how developers can use their existing agents to learn whether AI assistants find, understand and appropriately recommend their products.

**Status** · Draft GEO manifest and local validator. The first pilot will use RelayRunner. There is no installable toolkit or hosted service yet.

Start with the [product brief](PRODUCT.md) for the current direction, principles and unresolved decisions. The [opportunity assessment](opportunity.md) preserves the original market research, competitor analysis and pricing experiments.

The first question we want a maintainer to be able to ask in their own workspace is this one.

> When someone describes the problem we solve without naming us, what do assistants recommend, what are they missing, and what should we change?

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
