# /// script
# requires-python = ">=3.10"
# dependencies = ["ruamel.yaml>=0.18,<0.20", "jsonschema>=4.22,<5", "rfc3986-validator>=0.1.1"]
# ///
"""Validate GEO manifests locally without contacting evidence URLs."""

import argparse
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from ruamel.yaml import YAML, YAMLError

ROOT = Path(__file__).resolve().parents[1]
schema = json.loads((ROOT / "schemas/geo.schema.json").read_text())
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema, format_checker=FormatChecker())


def load_manifest(path):
    try:
        data = YAML(typ="safe", pure=True).load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, YAMLError) as exc:
        raise ValueError(str(exc)) from exc

    errors = [f"{e.json_path}: {e.message}" for e in validator.iter_errors(data)]
    if errors:
        raise ValueError("\n".join(errors))

    product = data["product"]
    names = [product["name"], *product.get("aliases", [])]
    for key, scenario in data["scenarios"].items():
        audience = scenario.get("audience")
        if audience is not None and audience not in data.get("audiences", {}):
            errors.append(f"scenarios.{key}.audience: unknown audience {audience!r}")
        for ref in scenario["capabilities"]:
            if ref not in data["capabilities"]:
                errors.append(f"scenarios.{key}: unknown capability {ref!r}")
        for index, question in enumerate(scenario["questions"]):
            for name in names:
                if re.search(rf"(?<!\w){re.escape(name.strip())}(?!\w)", question, re.I):
                    print(f"{path}: warning: scenarios.{key}.questions[{index}] may reveal the product ({name})", file=sys.stderr)
    if errors:
        raise ValueError("\n".join(errors))
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    failed = False
    for path in parser.parse_args().files:
        try:
            load_manifest(path)
        except ValueError as error:
            print(f"{path}: {error}")
            failed = True
        else:
            print(f"{path}: valid")
    raise SystemExit(failed)
