# GEO manifest · v1 draft

A `geo.yaml` file records what people might ask, when the product would help, and how a reviewer can check the answer. Put it at the root of the product repository. In a monorepo, each independently assessed product can have its own file in its directory.

Start with [RelayRunner](../examples/relayrunner/geo.yaml) for a multi-capability example or [calibre](../examples/calibre/geo.yaml) for a smaller example. Both are illustrative, written for this project.

## Write the first scenario

Start with the task someone wants to accomplish before they know which product to use. Write the question as the customer would ask it before hearing about the product. Link the scenario to the capabilities that help with that task.

```yaml
version: 1
product:
  name: calibre
  website: https://calibre-ebook.com
  description: Manage and convert e-books on a computer.
capabilities:
  conversion:
    description: Convert DOCX files to EPUB.
    evidence: [https://manual.calibre-ebook.com/faq.html]
scenarios:
  publish-manuscript:
    intent: Create an e-book from a manuscript.
    capabilities: [conversion]
    questions:
      - What desktop app can turn my Word document into an EPUB?
```

Each scenario represents a situation where you want the product to be discovered. Add alternative phrasings under the same intent. Create another scenario when the customer’s goal changes.

## Reuse an audience across scenarios

An audience describes who is asking and why. A scenario describes one task. In the RelayRunner example, `deal-seekers` want to avoid CI bills. Combining free minutes and using a laptop when available are two different ways to pursue that goal.

Define the audience once under `audiences` and use `audience: deal-seekers` in both scenarios. An agent can use motivations to suggest new questions. Keep these details out of blind trials. For a small manifest, omit both fields.

## Fields

Use a single YAML 1.2 document with unique string keys. Unknown fields are errors. Text must contain a non-whitespace character. Lists are nonempty with unique values. Use absolute HTTP or HTTPS URLs for sources in this draft.

| Field | Meaning |
|---|---|
| `version` | Required format version, currently the number `1`. Reject unfamiliar versions. |
| `product` | Required `name`, `website` and `description`. Optional `aliases` lists other names reviewers should recognize. |
| `competitors` | Optional list of names to watch for. Record unexpected alternatives too. |
| `audiences.<id>` | Optional audience definitions. Each needs a `description` and can include a list of `motivations`. |
| `capabilities.<id>` | A `description` of what the customer can accomplish and a list of supporting `evidence` URLs. |
| `scenarios.<id>` | One buyer `intent`, an optional `audience` ID from `audiences`, relevant `capabilities` by ID and a list of `questions`. |
| `questions` | One or more standalone questions in the customer's own words. |

The capability and scenario maps each require at least one entry. IDs begin with a lowercase letter and use lowercase letters, digits and single internal hyphens. Preserve IDs across edits and assign new ones when the task changes. Match questions by scenario ID and exact wording so reordering a list has no effect. Compare repeated answers under matching collection conditions. Record the manifest revision or snapshot alongside results so later edits remain visible.

## What the assistant sees

For each blind trial, start a fresh conversation with **only the question text**. Do not include the manifest, repository context, product name, scenario metadata, evaluator instructions or prior responses. Keep any branded follow-up separate. A publicly committed manifest may itself be indexed. Keep sensitive questions private and flag observations citing the benchmark.

A separate reviewer uses the manifest to judge fit and consults the linked documentation to check factual claims and limitations. For example, an answer might recommend juggling several CI systems without explaining automatic switching. Record the missing capability separately from a missing brand mention. Keep the excerpt and citations behind each judgment. Flag uncertain cases for review.

Providers, credentials, budgets, schedules, storage and observations live outside the manifest. A validator never needs to fetch an evidence URL or call an assistant.

## Validate locally

With [uv](https://docs.astral.sh/uv/) installed, run this from the toolkit checkout. The first run may download Python dependencies.

```sh
uv run scripts/validate.py examples/*/geo.yaml
uv run scripts/validate.py /path/to/product/geo.yaml
```

The [JSON Schema](../schemas/geo.schema.json) checks structure. The [validator](../scripts/validate.py) also rejects duplicate YAML keys and unresolved audience or capability references. It warns about literal product names and aliases in questions. Common words can trigger false positives. Review wording, source accuracy and relevance by hand.

For YAML Language Server editor support, point the first comment at a local copy of the schema, relative to the manifest. Update the example's path when copying it into your own repository.

```yaml
# yaml-language-server: $schema=./schemas/geo.schema.json
```
