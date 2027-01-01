"""Read a saved scan without launching collectors. Defaults to the newest matching plan."""
import argparse
import json
import sys
from pathlib import Path


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def report(directory=None, product=None, scenario=None, question=None, collector=None):
    if directory:
        paths = [directory / "plan.json"]
    else:
        paths = sorted(Path(".geo/runs").glob("*/plan.json"),
                       key=lambda p: p.stat().st_mtime_ns, reverse=True)
    filters = {"scenario": scenario, "question": question, "collector": collector}
    for path in paths:
        plan = read(path)
        if not isinstance(plan.get("manifest"), dict) or "jobs" not in plan:
            continue  # Skip pre-collector prototypes.
        name = plan["manifest"]["product"]["name"]
        if product and name.casefold() != product.casefold():
            continue
        jobs = [(index, job) for index, job in enumerate(plan["jobs"], 1)
                if all(value is None or job[key] == value for key, value in filters.items())]
        if not jobs:
            continue
        print(f"{name} · {path.resolve()}")
        complete = 0
        for index, job in jobs:
            record = path.with_name(f"{index:03}.json")
            print(f"\n## {job['collector']} / {job['scenario']} / {job['question']}")
            if not record.exists():
                print(f"Missing observation ({record.name})")
                continue
            data = read(record)
            if any(data.get(key) != value for key, value in job.items()):
                raise ValueError(f"Record does not match plan: {record}")
            print(record.resolve())
            if data.get("status") != "complete" or not data.get("answer"):
                print("Incomplete or failed observation")
                continue
            complete += 1
            print(data.get("started"), data.get("model") or "model undisclosed")
            print("Reported activity:", [a.get("tool") or a.get("type") for a in data["activity"]])
            print(data["answer"])
        print(f"\n{complete}/{len(jobs)} selected observations complete")
        return
    raise ValueError("No matching saved scan found")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?")
    for field in ("product", "scenario", "question", "collector"):
        parser.add_argument("--" + field)
    try:
        report(**vars(parser.parse_args()))
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
