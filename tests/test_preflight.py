import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "preflight.py"
SPEC = importlib.util.spec_from_file_location("preflight", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(module)


class PreflightTests(unittest.TestCase):
    def test_required_runner_files_exist(self):
        root = SCRIPT.resolve().parents[1]
        self.assertTrue((root / "README.md").is_file())
        self.assertTrue((root / "runner" / "README.md").is_file())

    def test_workflow_directory_exists(self):
        root = SCRIPT.resolve().parents[1]
        self.assertTrue((root / ".github" / "workflows").is_dir())


if __name__ == "__main__":
    unittest.main()
