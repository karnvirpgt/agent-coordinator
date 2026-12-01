"""Run with python3 -m unittest discover -s tests. Uses only disposable projects."""
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "framework"


class RelayTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.file = self.project / "handoff/COORDINATOR.md"
        self.file.parent.mkdir()
        self.template = (ROOT / "templates/HANDOFF.md").read_text()
        self.values = {
            "Relay": "cycle-1", "Outcome": "Ship the reader", "Gate": "Stage review",
            "Next": "`make check`", "Risks": "Pending fixture", "Unverified": "Launch",
            "Now": "Parser checked", "Ownership": "Engine: checkout saved", "Do not touch": "Release",
        }

    def check_cli(self, *args, expected=0, tool="succession-check"):
        result = subprocess.run([ROOT / f"bin/{tool}.py", self.project, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def fill(self):
        text = self.template
        self.values.update(line.split(": ", 1) for line in self.check_cli("--facts").splitlines())
        for key, value in self.values.items():
            heading = f"## {key}\n"
            old = text.split(heading)[1].splitlines()[0]
            text = text.replace(heading + old, heading + value, 1)
        self.file.write_text(text)
        return text

    def test_transfer(self):
        for args in (["init", "-q"], ["-c", "user.name=test", "-c", "user.email=test@invalid",
                                       "commit", "--allow-empty", "-qm", "baseline"]):
            subprocess.run(["git", *args], cwd=self.project, check=True)
        self.file.write_text(self.template)
        self.check_cli(expected=1)
        original = self.fill()
        self.check_cli(tool="handoff-lint")
        self.check_cli()
        self.check_cli("--accepted", expected=1)
        receipt = "\n".join(f"{label}: {self.values[key]}" for label, key in [
            ("Relay", "Relay"), ("Outcome", "Outcome"), ("Gate", "Gate"), ("HEAD", "HEAD"),
            ("Next command", "Next"), ("Top risk", "Risks"), ("Unverified", "Unverified")])
        accepted = original.replace("## Accepted\n", "## Accepted\n" + receipt + "\n")
        for stale in ("Gate: Wrong gate", "Relay: cycle-0"):
            field = stale.split(":")[0]
            self.file.write_text(accepted.replace(f"{field}: {self.values[field]}", stale))
            self.check_cli("--accepted", expected=1)
        self.file.write_text(accepted)
        self.check_cli("--accepted")
        self.check_cli(expected=1)  # no replay as a fresh handoff
        (self.project / "pending work.txt").touch()
        self.check_cli("--accepted", expected=1)
        self.fill()
        self.check_cli()

    def test_non_git(self):
        self.fill()
        self.assertEqual(self.values["HEAD"], "non-git")
        self.check_cli()
