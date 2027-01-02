"""Exercise the release guard itself, including fail-closed counterexamples."""
import contextlib
import io
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from scripts import verify_release as release


class ReleaseGuardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for line in (release.ROOT / release.MANIFEST).read_text(encoding="utf-8").splitlines():
            _, name = line.split("  ", 1)
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(release.ROOT / name, target)
        shutil.copyfile(release.ROOT / release.MANIFEST, self.root / release.MANIFEST)
        guard = patch.object(release, "ROOT", self.root)
        guard.start()
        self.addCleanup(guard.stop)

    def test_valid_source(self):
        with contextlib.redirect_stdout(io.StringIO()):
            version, index = release.source_check()
        self.assertEqual(version, release.source_version())
        self.assertIn("aicf_reference/catalog.json", index)

    def test_version_mismatch(self):
        path = self.root / "aicf_reference/__init__.py"
        path.write_text('__version__ = "0.0.0"\n', encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Version mismatch"):
            release.source_check()

    def test_altered_payload(self):
        (self.root / "aicf_reference/catalog.json").write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "SHA-256 mismatch"):
            release.source_check()

    def test_duplicate_manifest_entry(self):
        path = self.root / release.MANIFEST
        with path.open("a", encoding="utf-8") as stream:
            stream.write(path.read_text(encoding="utf-8").splitlines()[0] + "\n")
        with self.assertRaisesRegex(RuntimeError, "duplicate"):
            release.source_check()

    def test_missing_manifest_entry_in_checkout(self):
        path = self.root / release.MANIFEST
        lines = path.read_text(encoding="utf-8").splitlines()
        tracked = {line.split("  ", 1)[1] for line in lines}
        path.write_text("\n".join(lines[1:]) + "\n", encoding="utf-8")
        (self.root / ".git").mkdir()
        with patch.object(release, "tracked", return_value=tracked):
            with self.assertRaisesRegex(RuntimeError, "exactly the tracked"):
                release.source_check()
