"""Run the probe's serve-mode smoke test when a binary exists.

Most hosts have no compiler, and this repository never commits binaries, so the
common case is a clean skip rather than a failure. When a binary is present the
checks are real: GET and HEAD on /health, POST and unknown paths, an 8 KiB path,
and the body shape.
"""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "probe" / "out"
SCRIPT = ROOT / "probe" / "smoke-test.sh"


def can_execute(candidate):
    """True only when this host can run the file as the probe.

    probe/build.sh writes cross-compiled ARM targets into probe/out, which an
    x86_64 host cannot execute; selecting one by name alone turns the suite red
    instead of skipping it.
    """
    try:
        result = subprocess.run(
            [str(candidate), "--help"], capture_output=True, text=True, timeout=10
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0 and "usage: probe" in result.stdout


def find_binary(out_dir=None):
    out_dir = OUT if out_dir is None else Path(out_dir)
    explicit = os.environ.get("PROBE_BIN")
    if explicit and Path(explicit).is_file() and can_execute(Path(explicit)):
        return Path(explicit)
    if out_dir.is_dir():
        for candidate in sorted(out_dir.iterdir()):
            if candidate.is_file() and candidate.name.startswith("probe") \
                    and not candidate.name.endswith((".txt", ".dynamic")):
                if os.access(candidate, os.X_OK) and can_execute(candidate):
                    return candidate
    return None


class ProbeSelectionTests(unittest.TestCase):
    def test_a_file_that_cannot_run_here_is_not_selected(self):
        with tempfile.TemporaryDirectory() as directory:
            decoy = Path(directory) / "probe-armv7-musl"
            decoy.write_text("not a program\n")
            os.chmod(decoy, 0o755)
            self.assertFalse(can_execute(decoy))
            with mock.patch.dict(os.environ, {"PROBE_BIN": ""}):
                self.assertIsNone(find_binary(directory))


class ProbeSmokeTests(unittest.TestCase):
    def test_serve_mode_smoke(self):
        binary = find_binary()
        if binary is None:
            self.skipTest("no probe binary built; run sh probe/build.sh first")
        if shutil.which("sh") is None or shutil.which("curl") is None:
            self.skipTest("sh or curl unavailable")
        result = subprocess.run(
            ["sh", str(SCRIPT), "8099", str(binary)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
