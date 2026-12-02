import json
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class PendingLargeFilesTests(unittest.TestCase):
    def test_reports_only_pending_large_regular_files(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / "small.txt").write_text("x" * 10)
            (root / "large.bin").write_bytes(b"x" * 1_000_001)
            subprocess.run(["git", "add", "small.txt"], cwd=root, check=True)
            (root / "large.bin").write_bytes(b"y" * 1_000_001)

            result = subprocess.run(
                ["python3", str(SCRIPTS / "pending_large_files.py"), "--repo", str(root)],
                check=True,
                capture_output=True,
                text=True,
            )
            payload = json.loads(result.stdout)
            paths = [item["path"] for item in payload["files"]]
            self.assertEqual(paths, ["large.bin"])
            self.assertEqual(payload["threshold_bytes"], 1_000_000)


if __name__ == "__main__":
    unittest.main()