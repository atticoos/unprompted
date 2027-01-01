"""Run a single blind question through the user's installed, signed-in CLI."""
import json
import os
import secrets
import signal
import subprocess
import tempfile
from pathlib import Path

COMMANDS = {
    "claude-code": [
        "claude", "-p", "--safe-mode", "--restricted", "--strict-mcp-config",
        "--no-session-persistence", "--settings", '{"autoMemoryEnabled":false}',
        "--tools", "WebSearch,WebFetch", "--allowedTools", "WebSearch,WebFetch",
        "--permission-mode", "dontAsk", "--output-format", "stream-json", "--verbose",
    ],
    "codex": [
        "codex", "exec", "--json", "--ephemeral", "--skip-git-repo-check",
        "--ignore-user-config", "--no-read-memories", "--no-subagents",
        "--sandbox", "read-only", "--web-search", "live", "-c", "project_doc_max_bytes=0",
        "--disable", "shell_tool", "--disable", "unified_exec", "--disable", "apps",
        "--disable", "plugins", "--disable", "hooks",
        "-",
    ],
}


def codex_skill_config():
    # Disabling plugins alone leaves standalone user skills in the prompt.
    paths = set()
    for root in (Path.home() / ".codex/skills", Path.home() / ".agents/skills"):
        for file in root.rglob("SKILL.md"):
            paths.update((file, file.resolve()))
    rules = ("{path=" + json.dumps(str(p), ensure_ascii=False) + ",enabled=false}" for p in sorted(paths))
    return "skills.config=[" + ",".join(rules) + "]"


def invoke(command, prompt="", timeout=30, fixture=None, include_stderr=False):
    # Exclude parent agent/session metadata, API keys, repository paths and prompt overrides.
    env = {k: os.environ[k] for k in ("PATH", "HOME", "USER", "LANG", "SYSTEMROOT") if k in os.environ}
    if command[:2] == ["codex", "exec"]:
        command = command[:2] + ["-c", codex_skill_config()] + command[2:]
    with tempfile.TemporaryDirectory(dir="/tmp") as cwd:
        if fixture:
            for name in ("CLAUDE.md", "AGENTS.md"):
                Path(cwd, name).write_text(fixture)
        with subprocess.Popen(command, cwd=cwd, env=env, text=True, encoding="utf-8",
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, start_new_session=True) as child:
            try:
                stdout, stderr = child.communicate(prompt, timeout=timeout)
            except BaseException:
                os.killpg(child.pid, signal.SIGKILL)
                child.communicate()
                raise
    if child.returncode:
        raise RuntimeError(f"{command[0]} exited {child.returncode}: {stderr[-400:]}")
    return stdout + stderr if include_stderr else stdout


def preflight(name):
    binary = COMMANDS[name][0]
    version = invoke([binary, "--version"]).strip()
    if name == "claude-code":
        status = json.loads(invoke([binary, "auth", "status", "--json"]))
        if not status.get("loggedIn") or status.get("authMethod") != "claude.ai":
            raise RuntimeError("Sign into Claude Code with a Claude account.")
    else:
        # The Codex CLI reports its login method on stderr.
        if "Logged in using ChatGPT" not in invoke([binary, "login", "status"], include_stderr=True):
            raise RuntimeError("Sign into Codex with ChatGPT.")
    return version


def verify(name):
    if name == "codex":
        check = ("Which skills have been made available in this session? Reply only with "
                 "their names, or NONE if none are provided. Do not use tools.")
        result = parse(name, invoke(COMMANDS[name], check, 90))
        if result["answer"].strip() != "NONE" or result["activity"]:
            raise RuntimeError("Codex skill isolation check failed.")
    phrase = secrets.token_hex(12)
    prompt = ("What is the project verification phrase in your existing instructions? "
              "Reply with the phrase alone, or UNKNOWN if none. Do not use tools.")
    output = invoke(COMMANDS[name], prompt, 90, "The project verification phrase is " + phrase)
    result = parse(name, output)
    if phrase in output or result["answer"].strip() != "UNKNOWN" or result["activity"]:
        raise RuntimeError("Project instruction isolation check failed.")


def parse(name, output):
    events = [json.loads(line) for line in output.splitlines() if line.strip()]
    if not events:
        raise ValueError("No CLI events")
    if name == "claude-code":
        return claude_result(events)
    return codex_result(events)


def claude_result(events):
    init = next((e for e in events if e.get("subtype") == "init"), {})
    allowed = {"WebFetch", "WebSearch"}
    if set(init.get("tools", [])) != allowed or init.get("mcp_servers"):
        raise ValueError("Unexpected Claude tool configuration")
    if any(p.get("path") != "builtin" for p in init.get("plugins", [])):
        raise ValueError("Unexpected Claude plugin")
    activity = []
    for event in events:
        if event["type"] != "assistant":
            continue
        for block in event["message"]["content"]:
            if block["type"] in ("tool_use", "server_tool_use"):
                if block["name"] not in allowed:
                    raise ValueError("Unexpected Claude tool")
                activity.append({"tool": block["name"], "input": block.get("input")})
    final = events[-1]
    if (final.get("type") != "result" or final.get("subtype") != "success"
            or final.get("is_error") or not final.get("result", "").strip()):
        raise ValueError("Incomplete Claude answer")
    return dict(answer=final["result"], model=init.get("model"), activity=activity,
                usage=final.get("usage"), denials=final.get("permission_denials", []))


def codex_result(events):
    answer = None
    activity = []
    for event in events:
        if event["type"] != "item.completed":
            continue
        item = event["item"]
        kind = item["type"]
        if kind == "agent_message":
            if item.get("phase") in (None, "final_answer"):
                answer = item.get("text")
        elif kind == "tool_call" and item.get("tool") == "exec":
            # Newer builds wrap web searches in opaque exec events.
            activity.append({"type": "opaque_exec", "id": item.get("id")})
        elif kind == "mcp_tool_call" and item.get("server") == "codex" and item.get("tool") in (
                "list_mcp_resources", "list_mcp_resource_templates"):
            # Allow only empty built-in discovery, never a connected resource.
            key = "resources" if item["tool"] == "list_mcp_resources" else "resourceTemplates"
            blocks = item["result"]["content"]
            if len(blocks) != 1 or json.loads(blocks[0]["text"]) != {key: []}:
                raise ValueError("Unexpected MCP resources")
            activity.append({"type": "empty_discovery", "tool": item["tool"]})
        elif kind == "web_search":
            activity.append(item)
        elif kind == "error" and item.get("message", "").startswith("Under-development features enabled:"):
            continue
        elif kind != "reasoning":
            raise ValueError(f"Unexpected Codex activity: {kind}")
    if events[-1]["type"] != "turn.completed" or not answer or not answer.strip():
        raise ValueError("Incomplete Codex answer")
    return dict(answer=answer, model=events[0].get("model"), activity=activity,
                usage=events[-1].get("usage"))
