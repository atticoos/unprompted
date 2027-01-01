# Working on Unprompted

## Commits

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for every new commit in this repository. Write the subject as `type(scope): description`. The scope is optional. Use a short imperative description and choose the type by the primary purpose of the change.

- `feat(scan): collect first answers from local CLIs`
- `fix(codex): exclude user skills from discovery runs`
- `docs: explain the GEO manifest`

Use `!` before the colon for a breaking change and explain the migration in the commit body.

## Local checks

Run these from the repository root when changing manifests or collectors.

```sh
uv run scripts/validate.py examples/*/geo.yaml
uv run scripts/test_scan.py
```

A scan without `--live` previews the questions. Live scans use the signed-in accounts' allowances. Keep private observations under `.geo/runs/` out of commits.

## Discovery requests

For natural-language requests to test product discovery or explain saved results, follow [skills/unprompted/SKILL.md](skills/unprompted/SKILL.md). Reviewing previous answers never requires a live scan.
