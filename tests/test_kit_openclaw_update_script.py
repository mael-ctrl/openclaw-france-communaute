"""Exécute le script avec doubles isolés : aucun moteur Docker/service réel."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

DL = Path(os.environ.get("KIT_OPENCLAW_DL", Path(__file__).resolve().parents[1] / "sites/openclaw-france/dl"))

RECORDER = r"""
import json, os, sys
from pathlib import Path
name = Path(sys.argv[0]).name
args = sys.argv[1:]
with open(os.environ["TEST_CALLS"], "a") as f:
    f.write(json.dumps({"name": name, "args": args, "cwd": os.getcwd(),
                       "context": os.environ.get("DOCKER_CONTEXT"),
                       "project": os.environ.get("COMPOSE_PROJECT_NAME"),
                       "files": os.environ.get("COMPOSE_FILE")}) + "\n")
stage = ""
if name == "docker" and len(args) > 1:
    stage = "backup" if args[1] == "run" else args[1]
if name == "openclaw":
    stage = "backup" if args[0] == "backup" else args[0]
sys.exit(42 if stage and stage == os.environ.get("TEST_FAIL") else 0)
"""

class UpdateScriptTest(unittest.TestCase):
    def run_script(self, *, mode="docker", fail="", missing=False, skip=False,
                   args=("--oui",), answer=""):
        with tempfile.TemporaryDirectory(prefix="kit-update-") as tmp:
            root = Path(tmp)
            home = root / "home avec espaces"
            binaries = home / ".local/bin"
            binaries.mkdir(parents=True)
            kit = root / "kit avec espaces"
            shutil.copytree(DL / "kit-openclaw", kit)
            for name in ("docker", "openclaw", "curl"):
                p = binaries / name
                p.write_text("#!" + sys.executable + "\n" + RECORDER)
                p.chmod(0o700)
            if missing:
                (kit / "scripts/sauvegarde.sh").unlink()
            log = root / "calls.jsonl"
            env = {"HOME": str(home), "PATH": os.defpath, "TMPDIR": str(root),
                   "MODE": mode, "TEST_CALLS": str(log), "TEST_FAIL": fail,
                   "DOCKER_CONTEXT": "test-only-no-real-engine",
                   "COMPOSE_PROJECT_NAME": "isolated-test",
                   "COMPOSE_FILE": "docker-compose.yml:override-test.yml"}
            if skip:
                env["FAIRE_SAUVEGARDE"] = "0"
            run = subprocess.run(["/bin/bash", str(kit / "scripts/mise-a-jour.sh"), *args],
                                 input=answer, env=env, cwd=root, text=True,
                                 capture_output=True, timeout=15)
            calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
            for call in calls:
                self.assertEqual(call["context"], env["DOCKER_CONTEXT"])
                self.assertEqual(call["project"], env["COMPOSE_PROJECT_NAME"])
                self.assertEqual(call["files"], env["COMPOSE_FILE"])
                if call["name"] == "docker":
                    self.assertEqual(Path(call["cwd"]).resolve(), kit.resolve())
            return run, calls

    def stages(self, calls):
        return ["backup" if c["args"][1] == "run" else c["args"][1]
                for c in calls if c["name"] == "docker"]

    def test_docker_backup_pull_stop_up_in_same_project(self):
        run, calls = self.run_script()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(self.stages(calls), ["backup", "pull", "stop", "up", "ps"])
        self.assertEqual(calls[0]["args"], ["compose", "run", "-T", "--rm", "openclaw-cli",
                         "backup", "create", "--output", "/home/node/sauvegardes", "--verify"])
        self.assertEqual(next(c["args"] for c in calls if c["args"][:2] == ["compose", "stop"]),
                         ["compose", "stop", "openclaw-gateway"])
        self.assertFalse(any(c["name"] == "openclaw" for c in calls))

    def test_each_failed_stage_blocks_all_later_stages(self):
        stages = ["backup", "pull", "stop", "up"]
        for index, fail in enumerate(stages):
            with self.subTest(stage=fail):
                run, calls = self.run_script(fail=fail)
                self.assertNotEqual(run.returncode, 0)
                self.assertEqual(self.stages(calls), stages[:index + 1])
                self.assertFalse(any(c["name"] == "curl" for c in calls))
                self.assertNotIn("Mise à jour terminée.", run.stdout)

    def test_missing_required_backup_aborts_before_update(self):
        run, calls = self.run_script(missing=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(calls, [])
        self.assertIn("sauvegarde.sh", run.stderr)

    def test_explicit_backup_opt_out_does_not_skip_stop(self):
        run, calls = self.run_script(missing=True, skip=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(self.stages(calls), ["pull", "stop", "up", "ps"])

    def test_decline_and_eof_never_update(self):
        for answer in ("n\n", ""):
            with self.subTest(answer=answer):
                run, calls = self.run_script(args=(), answer=answer)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertEqual(calls, [])
                self.assertIn("annulée", run.stdout)

    def test_help_never_updates(self):
        run, calls = self.run_script(args=("--help",))
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(calls, [])

    def test_classic_and_auto_do_not_use_docker(self):
        for mode in ("classique", "auto"):
            with self.subTest(mode=mode):
                run, calls = self.run_script(mode=mode)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertEqual([c["args"][0] for c in calls],
                                 ["backup", "update", "--version", "doctor", "gateway"])
                self.assertTrue(all(c["name"] == "openclaw" for c in calls))

    def test_script_syntax_and_archive_match(self):
        script = DL / "kit-openclaw/scripts/mise-a-jour.sh"
        run = subprocess.run(["/bin/bash", "-n", str(script)], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        with zipfile.ZipFile(DL / "kit-openclaw.zip") as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.read("scripts/mise-a-jour.sh"), script.read_bytes())

if __name__ == "__main__":
    unittest.main()
