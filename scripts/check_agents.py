"""Check the size of repository-owned Codex instruction files."""

import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parent.parent
BASE = "AGENTS.md"
OVERRIDE = "AGENTS.override.md"
DEFAULT_MAX_BYTES = 32 * 1024
EXCLUDED_DIRS = {".venv", "__pycache__", "build", "dist", "node_modules", "vendor"}
PATCH_PATH = re.compile(r"^\*\*\* (?:Add File|Update File|Delete File|Move to): (.+)$")


def instruction_paths(root):
    result = subprocess.run(
        [
            "git", "ls-files", "-z", "--cached", "--others", "--exclude-standard",
            "--", f":(glob)**/{BASE}", f":(glob)**/{OVERRIDE}",
        ],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=True,
    )
    for entry in sorted(set(result.stdout.split(b"\0")) - {b""}):
        relative = Path(os.fsdecode(entry))
        folders = relative.parts[:-1]
        if EXCLUDED_DIRS.intersection(folders) or folders[:2] == ("tests", "results"):
            continue
        path = root / relative
        # Ignore deleted index entries and links, including linked parent directories.
        if path.is_file() and path.resolve() == path:
            yield relative


def check_instructions(root, max_bytes):
    messages = []
    failed = False
    sizes = {}
    for relative in instruction_paths(root):
        data = (root / relative).read_bytes()
        try:
            content = data.decode("utf-8-sig")
        except UnicodeError:
            messages.append(f"エラー: {relative.as_posix()!r} は UTF-8 で読み取れません。")
            failed = True
            continue

        if content.strip():
            sizes[relative] = len(data)
        if relative.name == BASE:
            lines = len(content.splitlines())
            limit = 400 if relative.parent == Path(".") else 100
            if lines > limit:
                messages.append(f"エラー: {relative.as_posix()!r} は {lines} 行（上限 {limit} 行）。")
                failed = True
            elif limit == 400 and lines > 200:
                messages.append(f"警告: {relative.as_posix()!r} は {lines} 行（目標 200 行）。")

    # Intermediate paths without their own instructions inherit the same total.
    for directory in sorted({path.parent for path in sizes}):
        total = 0
        for ancestor in (directory, *directory.parents):
            total += sizes.get(ancestor / OVERRIDE, sizes.get(ancestor / BASE, 0))
        if total > max_bytes:
            messages.append(
                f"警告: {directory.as_posix()!r} までの指示は合計 {total} バイト"
                f"（上限 {max_bytes} バイト）。"
            )
    return failed, messages


def should_check(payload):
    if not isinstance(payload, dict) or payload.get("hook_event_name") != "PostToolUse":
        return False
    tool = payload.get("tool_name")
    if tool == "Bash":
        # Shell commands can edit files indirectly. Never execute or log their input.
        return True
    if tool not in {"apply_patch", "Edit", "Write"}:
        return False
    tool_input = payload.get("tool_input")
    patch = tool_input.get("command") if isinstance(tool_input, dict) else None
    if not isinstance(patch, str):
        return True
    lines = patch.strip().splitlines()
    if not lines or lines[0] != "*** Begin Patch" or lines[-1] != "*** End Patch":
        return True
    paths = [match[1] for line in lines if (match := PATCH_PATH.fullmatch(line))]
    return not paths or any(
        PurePosixPath(path.replace("\\", "/")).name in {BASE, OVERRIDE} for path in paths
    )


def parse_max_bytes(value):
    try:
        limit = int(value)
    except ValueError:
        limit = -1
    if limit < 0:
        raise ValueError("project_doc_max_bytes には 0 以上の整数を指定してください。")
    return limit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hook", action="store_true", help="Read a Codex PostToolUse event.")
    parser.add_argument(
        "--project-doc-max-bytes",
        default=os.environ.get("ANYVER_PROJECT_DOC_MAX_BYTES", str(DEFAULT_MAX_BYTES)),
        help="Byte budget for each instruction chain (default: 32768).",
    )
    args = parser.parse_args()
    if args.hook:
        try:
            payload = json.load(sys.stdin.buffer)
        except (ValueError, OSError):
            payload = None
        # An unreadable payload cannot identify what changed.
        if payload is not None and not should_check(payload):
            return 0

    try:
        max_bytes = parse_max_bytes(args.project_doc_max_bytes)
        failed, messages = check_instructions(ROOT, max_bytes)
    except (OSError, subprocess.SubprocessError):
        failed, messages = True, ["エラー: Git または指示ファイルを読み取れません。"]
    except ValueError as error:
        failed, messages = True, [f"エラー: {error}"]

    if args.hook:
        if messages:
            print(json.dumps({
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse",
                    "additionalContext": "\n".join(messages),
                },
            }))
        return 0
    if messages:
        print("\n".join(messages), file=sys.stderr)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
