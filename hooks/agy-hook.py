#!/usr/bin/env python3
"""Antigravity lifecycle hook for beto-frega-skills (beto-mode).

Ports Claude's SessionStart and UserPromptSubmit hooks to Antigravity's
SessionStart and PreInvocation protojson contract:
  - `/beto-mode` or `/beto-mode on`: enables beto-mode for this conversation
    and injects the routing instructions + session memory file path.
  - `/beto-mode off`: disables beto-mode for this conversation.
  - On SessionStart (resume) or post-compaction PreInvocation (detected when
    initialNumSteps drops while beto-mode is on): re-injects routing and
    reminds the agent to read the session memory file if it exists.
"""

import json
import os
import sys


ON_COMMANDS = {
    "/beto-mode",
    "/beto-mode on",
    "/beto-frega-skills:beto-mode",
    "/beto-frega-skills:beto-mode on",
}
OFF_COMMANDS = {
    "/beto-mode off",
    "/beto-frega-skills:beto-mode off",
}


def emit(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False))
    sys.stdout.flush()


def inject(message: str) -> None:
    emit(
        {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": message,
                    }
                }
            ]
        }
    )


def load_routing(plugin_root: str, memory_path: str) -> str:
    routing_file = os.path.join(plugin_root, "hooks", "beto-mode-routing.md")
    try:
        with open(routing_file, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError:
        text = "Read the `beto-mode` skill in full and apply its principles."
    # Antigravity registers plugin skills by their plain name (without prefix).
    text = text.replace("beto-frega-skills:", "")
    return f"# beto-frega-skills\n\n{text.rstrip()}\n\nSession memory file: `{memory_path}`\n"


def session_paths(payload: dict):
    artifact_dir = payload.get("artifactDirectoryPath") or ""
    transcript = payload.get("transcriptPath") or ""
    if artifact_dir:
        scratch_dir = os.path.join(artifact_dir, "scratch")
        return (
            scratch_dir,
            os.path.join(scratch_dir, "beto-mode.on"),
            os.path.join(scratch_dir, "beto-mode.steps"),
            os.path.join(artifact_dir, "beto-mode.memory.md"),
        )
    if transcript:
        base = transcript[:-6] if transcript.endswith(".jsonl") else transcript
        return (
            os.path.dirname(base),
            base + ".beto-mode-on",
            base + ".beto-mode-steps",
            base + ".memory.md",
        )
    return None, None, None, None


def read_int(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return None


def write_text(path: str, content: str) -> None:
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except OSError:
        pass


def main() -> None:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        emit({})
        return

    plugin_root = os.environ.get("PLUGIN_ROOT") or os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
    scratch_dir, flag_path, steps_path, memory_path = session_paths(payload)
    if not flag_path:
        emit({})
        return

    event = payload.get("hookEventName", "")

    if event == "SessionStart":
        if os.path.isfile(flag_path):
            msg = load_routing(plugin_root, memory_path)
            if os.path.isfile(memory_path):
                msg += "The session was resumed. Read the session memory file now.\n"
            inject(msg)
        else:
            emit({})
        return

    if event == "PreInvocation":
        # Debounce: only evaluate user prompt / compaction once per user turn.
        if payload.get("invocationNum", 0) != 0:
            emit({})
            return

        prompt = (payload.get("lastUserInput") or "").strip()
        initial_steps = payload.get("initialNumSteps")

        if prompt in ON_COMMANDS:
            write_text(flag_path, "1\n")
            if isinstance(initial_steps, int):
                write_text(steps_path, f"{initial_steps}\n")
            inject(load_routing(plugin_root, memory_path))
            return

        if prompt in OFF_COMMANDS:
            for p in (flag_path, steps_path):
                try:
                    os.remove(p)
                except OSError:
                    pass
            emit({})
            return

        if os.path.isfile(flag_path) and isinstance(initial_steps, int):
            prev_steps = read_int(steps_path)
            write_text(steps_path, f"{initial_steps}\n")
            if prev_steps is not None and initial_steps < prev_steps:
                msg = load_routing(plugin_root, memory_path)
                if os.path.isfile(memory_path):
                    msg += "The session was compacted. Read the session memory file now.\n"
                inject(msg)
                return

        emit({})
        return

    emit({})


if __name__ == "__main__":
    main()
