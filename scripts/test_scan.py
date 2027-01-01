# /// script
# requires-python = ">=3.10"
# dependencies = ["ruamel.yaml>=0.18,<0.20", "jsonschema>=4.22,<5", "rfc3986-validator>=0.1.1"]
# ///
"""Offline collector tests. No account or model calls required."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collectors
import report
import scan
from validate import load_manifest

ROOT = Path(__file__).resolve().parents[1]


def events(*items):
    return "\n".join(json.dumps(i) for i in items)


def codex(text, *items):
    messages = [*items, dict(type="agent_message", text=text, phase="final_answer")]
    return events(*[dict(type="item.completed", item=i) for i in messages],
                  dict(type="turn.completed", usage={"input_tokens": 1}))


class ScanTests(unittest.TestCase):
    def test_plan(self):
        data = load_manifest(ROOT / "examples/relayrunner/geo.yaml")
        questions = data["scenarios"]["provider-choice"]["questions"]
        total = sum(len(s["questions"]) for s in data["scenarios"].values())
        self.assertEqual(len(scan.plan(data, collectors.COMMANDS)), total * len(collectors.COMMANDS))
        jobs = scan.plan(data, ["codex"], "provider-choice")
        self.assertEqual([job["question"] for job in jobs], questions)
        with self.assertRaises(ValueError):
            scan.plan(data, ["codex"], "missing")

    def test_question_filter(self):
        data = load_manifest(ROOT / "examples/relayrunner/geo.yaml")
        question = "Are there any tools for routing GitHub Action jobs to multiple runner providers?"
        jobs = scan.plan(data, collectors.COMMANDS, "provider-choice", question)
        self.assertEqual([job["collector"] for job in jobs], list(collectors.COMMANDS))
        self.assertTrue(all(job["question"] == question for job in jobs))
        with self.assertRaisesRegex(ValueError, "No exact match"):
            scan.plan(data, ["codex"], question=question[:-1])

    def test_report_keeps_partial_runs_and_filters_by_original_index(self):
        data = load_manifest(ROOT / "examples/calibre/geo.yaml")
        jobs = scan.plan(data, collectors.COMMANDS)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            scan.save(path / "plan.json", dict(manifest=data, jobs=jobs))
            scan.save(path / "002.json", dict(jobs[1], status="complete", answer="test answer", activity=[]))
            output = StringIO()
            with redirect_stdout(output):
                report.report(path)
            self.assertIn("Missing observation", output.getvalue())
            self.assertIn("1/2 selected observations complete", output.getvalue())
            with redirect_stdout(StringIO()) as filtered:
                report.report(path, collector="codex")
            self.assertIn("test answer", filtered.getvalue())
            self.assertNotIn("Missing observation", filtered.getvalue())
            with self.assertRaisesRegex(ValueError, "No matching"):
                report.report(path, question="unrelated")
            scan.save(path / "002.json", jobs[0])
            with self.assertRaisesRegex(ValueError, "does not match"):
                report.report(path, collector="codex")

    def test_clean_process(self):
        code = ("import os, json, sys; print(json.dumps([os.getcwd(),os.listdir(),"
                "os.getenv('OPENAI_API_KEY'),sys.stdin.read()]))")
        with patch.dict(os.environ, {"OPENAI_API_KEY": "fixture"}):
            path, files, key, question = json.loads(collectors.invoke(
                [sys.executable, "-c", code], "What's $(pwd)?"))
        self.assertEqual((files, key, question), ([], None, "What's $(pwd)?"))
        self.assertFalse(Path(path).exists())

    def test_codex(self):
        search = dict(type="web_search", query="ci")
        raw = codex("answer", dict(type="agent_message", phase="commentary", text="wait"), search)
        result = collectors.parse("codex", raw)
        self.assertEqual(result["activity"], [search])
        self.assertEqual(result["answer"], "answer")
        self.assertIsNone(result["model"])
        for raw in [codex("ok", dict(type="command_execution")), events(dict(type="turn.failed")),
                    codex("ok", dict(type="mcp_tool_call", server="external"))]:
            with self.assertRaises(ValueError):
                collectors.parse("codex", raw)

    def test_claude(self):
        init = dict(type="system", subtype="init", tools=["WebFetch", "WebSearch"], model="test")
        tool = dict(type="tool_use", name="WebSearch", input={"query": "ci"})
        msg = dict(type="assistant", message=dict(content=[tool]))
        end = dict(type="result", subtype="success", result="answer")
        result = collectors.parse("claude-code", events(init, msg, end))
        self.assertEqual(result["activity"][0]["input"]["query"], "ci")
        with self.assertRaises(ValueError):
            collectors.parse("claude-code", events(init, dict(end, is_error=True)))
        with self.assertRaises(ValueError):
            collectors.parse("claude-code", events(dict(init, tools=["Bash"]), end))

    def test_skill_leak_stops_run(self):
        with patch("collectors.invoke", return_value=codex("my-local-skill")):
            with self.assertRaisesRegex(RuntimeError, "skill isolation"):
                collectors.verify("codex")

    def test_product_context_stays_local_and_failure_is_saved(self):
        data = load_manifest(ROOT / "examples/calibre/geo.yaml")
        jobs = scan.plan(data, ["codex"])
        with tempfile.TemporaryDirectory() as tmp, patch("scan.preflight", return_value="test"), \
                patch("scan.verify"), patch("scan.invoke", side_effect=[codex("fine"), ""]) as call:
            original = Path.cwd()
            try:
                os.chdir(tmp)
                with self.assertRaises(ValueError):
                    scan.run(data, jobs * 3, 30)
                self.assertEqual(call.call_count, 2)
                call.assert_called_with(collectors.COMMANDS["codex"], jobs[0]["question"], 30)
                directory = next(Path(".geo/runs").iterdir())
                self.assertEqual(json.loads((directory / "001.json").read_text())["answer"], "fine")
                self.assertEqual(json.loads((directory / "002.json").read_text())["status"], "failed")
            finally:
                os.chdir(original)


if __name__ == "__main__":
    unittest.main()
