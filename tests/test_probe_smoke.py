"""Run the probe's serve-mode smoke test when a binary exists.

Most hosts have no compiler, and this repository never commits binaries, so the
common case is a clean skip rather than a failure. When a binary is present the
checks are real: GET and HEAD on /health, POST and unknown paths, an 8 KiB path,
and the body shape.
"""
import os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "probe" / "out"
SCRIPT = ROOT / "probe" / "smoke-test.sh"


def find_binary():
    explicit = os.environ.get("PROBE_BIN")
    if explicit and Path(explicit).is_file():
        return Path(explicit)
    if OUT.is_dir():
        for candidate in sorted(OUT.iterdir()):
            if candidate.is_file() and candidate.name.startswith("probe") \
                    and not candidate.name.endswith((".txt", ".dynamic")):
                if os.access(candidate, os.X_OK):
                    return candidate
    return None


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
