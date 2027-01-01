# /// script
# requires-python = ">=3.10"
# dependencies = ["ruamel.yaml>=0.18,<0.20", "jsonschema>=4.22,<5", "rfc3986-validator>=0.1.1"]
# ///
"""Preview a manifest or collect independent first answers from local CLIs."""

import argparse
import json
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from collectors import COMMANDS, invoke, parse, preflight, verify
from validate import load_manifest


def now():
    return datetime.now(timezone.utc).isoformat()


def plan(manifest, names, scenario=None, question=None):
    scenarios = manifest["scenarios"]
    if scenario and scenario not in scenarios:
        raise ValueError(f"Unknown scenario {scenario!r}")
    jobs = [
        dict(collector=name, scenario=key, audience=entry.get("audience"), question=q)
        for key, entry in scenarios.items() if not scenario or key == scenario
        for q in entry["questions"] if question is None or question == q
        for name in names
    ]
    if not jobs:
        raise ValueError("No exact match for the requested question")
    return jobs


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def run(manifest, jobs, timeout):
    names = list(dict.fromkeys(j["collector"] for j in jobs))
    versions = {name: preflight(name) for name in names}
    base = Path(".geo/runs")
    base.mkdir(mode=0o700, parents=True, exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix=now()[:10] + "-", dir=base))
    print(f"Saving to {directory}", flush=True)
    save(directory / "plan.json", dict(manifest=manifest, jobs=jobs, versions=versions,
                                       commands={k: COMMANDS[k] for k in names}))
    for name in names:
        print(f"Checking project instruction isolation for {name}", flush=True)
        verify(name)
    for index, job in enumerate(jobs, 1):
        name = job["collector"]
        print(f"{index}/{len(jobs)} {name} {job['scenario']}", flush=True)
        record = dict(job, version=versions[name], started=now(), project_check="passed")
        try:
            result = parse(name, invoke(COMMANDS[name], job["question"], timeout))
            record.update(result, status="complete")
        except (ValueError, KeyError, TypeError, RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
            record.update(status="failed", error=str(exc))
            raise
        finally:
            record["finished"] = now()
            save(directory / f"{index:03}.json", record)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--collector", choices=COMMANDS, action="append", required=True,
                        help="Repeat to compare multiple CLIs")
    parser.add_argument("--scenario", help="Restrict to a single scenario ID")
    parser.add_argument("--question", help="Only run this exact manifest question")
    parser.add_argument("--timeout", type=int, default=180, help="Seconds per question")
    parser.add_argument("--live", action="store_true", help="Use signed-in CLI allowances")
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("timeout must be positive")
    try:
        manifest = load_manifest(args.manifest)
        names = list(dict.fromkeys(args.collector))
        jobs = plan(manifest, names, args.scenario, args.question)
        checks = len(names) + int("codex" in names)
        print(f"{len(jobs)} observations + {checks} isolation checks")
        if args.live:
            run(manifest, jobs, args.timeout)
        else:
            print("Preview only. Add --live to use CLI subscriptions.")
            for job in jobs:
                print(f"{job['collector']} / {job['scenario']} / {job['question']}")
    except (ValueError, KeyError, TypeError, RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"Stopped: {exc}")


if __name__ == "__main__":
    main()
