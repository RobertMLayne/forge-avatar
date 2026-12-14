"""Check every shipped generator without writing into the working tree."""

import io
import os
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


def run_scaffold(script, directory):
    # Redirected Windows output can use a code page without the check mark.
    previous = Path.cwd()
    with io.TextIOWrapper(io.BytesIO(), encoding="cp1252") as output:
        try:
            os.chdir(directory)
            with redirect_stdout(output):
                runpy.run_path(str(script), run_name="__main__")
        finally:
            os.chdir(previous)


class ScaffoldWorkflowTests(unittest.TestCase):
    def test_generators_archive_placeholders_and_preserve_existing_files(self):
        repo = Path(__file__).resolve().parents[1]
        for script in (
            repo / "scaffold_forgeavatar.py",
            repo / "scaffold_forgeavatar (2).py",
            repo / "forgeavatar" / "scaffold_forgeavatar.py",
        ):
            with self.subTest(script=script), tempfile.TemporaryDirectory() as work:
                root = Path(work) / "forgeavatar"
                run_scaffold(script, work)
                self.assertFalse((root / ".github" / "workflows").exists())
                archive = root / "docs" / "legacy-workflow-placeholders"
                self.assertEqual(
                    {file.name: file.read_bytes() for file in archive.iterdir()},
                    {"gh-pages.yml.disabled": b"", "python.yml.disabled": b""},
                )

                config = root / "forgeavatar" / "config.py"
                config.write_bytes(b"# existing user configuration\n")
                run_scaffold(script, work)
                self.assertEqual(config.read_bytes(), b"# existing user configuration\n")
                self.assertFalse((root / ".github" / "workflows").exists())


if __name__ == "__main__":
    unittest.main()
