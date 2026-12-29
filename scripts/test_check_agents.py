"""Exercise the checker in disposable Git repositories."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class CheckAgentsTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="anyver-agents-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.script = self.root / "scripts/check_agents.py"
        self.script.parent.mkdir()
        shutil.copyfile(Path(__file__).with_name("check_agents.py"), self.script)

    def write(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(content.encode("utf-8"))

    def run_check(self, *args, event=None):
        return subprocess.run(
            [sys.executable, "-X", "utf8", str(self.script), *args],
            cwd=self.root / "scripts",
            input=json.dumps(event) if event is not None else "",
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def hook(self, tool, command):
        return self.run_check("--hook", event={
            "hook_event_name": "PostToolUse",
            "tool_name": tool,
            "tool_input": {"command": command},
        })

    def test_clean_checkout_with_untracked_instructions_is_silent(self):
        self.write("AGENTS.md", "共通\n" * 200)
        self.write("docs/AGENTS.md", "方針\n" * 100)
        result = self.run_check()
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))
        hook = self.hook("Bash", "write files indirectly")
        self.assertEqual((hook.returncode, hook.stdout, hook.stderr), (0, "", ""))

    def test_root_line_warning_and_errors(self):
        self.write("AGENTS.md", "rule\n" * 400)
        result = self.run_check()
        self.assertEqual(result.returncode, 0)
        self.assertIn("'AGENTS.md' は 400 行（目標 200 行）", result.stderr)

        self.write("AGENTS.md", "rule\n" * 400 + "no final newline")
        self.write("docs/AGENTS.md", "rule\r\n" * 101)
        self.write("docs/AGENTS.override.md", "replacement")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("'AGENTS.md' は 401 行（上限 400 行）", result.stderr)
        self.assertIn("'docs/AGENTS.md' は 101 行（上限 100 行）", result.stderr)

    def test_branch_totals_use_only_effective_files(self):
        self.write("AGENTS.md", "x" * 80)
        self.write("AGENTS.override.md", "親\n")  # 4 UTF-8 bytes
        self.write("docs/AGENTS.md", "a" * 7)
        self.write("docs/AGENTS.override.md", "\n")
        self.write("docs/spec/AGENTS.override.md", "子\n")
        self.write("src/AGENTS.md", "b" * 6)
        result = self.run_check("--project-doc-max-bytes", "11")
        self.assertEqual(result.returncode, 0)
        self.assertIn("'docs/spec' までの指示は合計 15 バイト（上限 11 バイト）", result.stderr)
        self.assertEqual(result.stderr.count("警告:"), 1, result.stderr)

    def test_default_budget_and_ignored_paths(self):
        self.write("AGENTS.md", "x" * 32768)
        self.write("docs/AGENTS.md", "x")
        self.write(".gitignore", "/ignored/\n")
        for folder in ("ignored", "node_modules/pkg", "vendor/lib", "tests/results"):
            self.write(f"{folder}/AGENTS.md", "rule\n" * 101)
        result = self.run_check()
        self.assertEqual(result.returncode, 0)
        self.assertIn("'docs' までの指示は合計 32769 バイト（上限 32768 バイト）", result.stderr)
        self.assertEqual(result.stderr.count("警告:"), 1, result.stderr)

    def test_patch_and_shell_hook_diagnostics(self):
        self.write("docs/AGENTS.md", "rule\n" * 101)
        unrelated_patch = "*** Begin Patch\n*** Update File: README.md\n*** End Patch"
        related_patch = (
            "*** Begin Patch\n*** Update File: docs/notes.md\n"
            "*** Move to: docs/AGENTS.override.md\n*** End Patch"
        )
        self.assertEqual(self.hook("apply_patch", unrelated_patch).stdout, "")
        for tool, command in (
            ("apply_patch", related_patch),
            ("apply_patch", "unknown input shape"),
            ("Bash", "echo secret-example > executed.txt"),
        ):
            with self.subTest(tool=tool, command=command):
                result = self.hook(tool, command)
                self.assertEqual((result.returncode, result.stderr), (0, ""))
                response = json.loads(result.stdout)["hookSpecificOutput"]
                self.assertEqual(response["hookEventName"], "PostToolUse")
                self.assertIn("'docs/AGENTS.md' は 101 行", response["additionalContext"])
                self.assertNotIn(command, result.stdout)
        self.assertFalse(list(self.root.rglob("executed.txt")))


if __name__ == "__main__":
    unittest.main()
