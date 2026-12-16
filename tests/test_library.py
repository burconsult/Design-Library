"""Use only local data and disposable installations, including on CI."""

import contextlib
from html.parser import HTMLParser
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check
import install


class Documentation(unittest.TestCase):
    def test_demo_assets(self):
        class Assets(HTMLParser):
            def handle_starttag(self, tag, attrs):
                if tag in {"img", "script", "link"}:
                    assets.append(dict(attrs)["href" if tag == "link" else "src"])

        for name in ("pelagic", "courtyard", "night-garden"):
            folder = ROOT / "examples" / name
            assets = []
            parser = Assets()
            parser.feed((folder / "index.html").read_text(encoding="utf-8"))
            parser.close()
            self.assertTrue(assets)
            for asset in assets:
                with self.subTest(example=name, asset=asset):
                    check.local_file(folder, folder, asset)

    def test_local_links(self):
        for doc in [*ROOT.glob("*.md"), *ROOT.glob("evals/*.md"), *ROOT.glob("examples/**/*.md")]:
            for raw in check.LINK.findall(doc.read_text(encoding="utf-8")):
                url = urlsplit(raw.strip("<>"))
                if url.scheme in ("https", "http", "mailto") or not url.path:
                    continue
                with self.subTest(doc=doc, link=raw):
                    self.assertFalse(url.scheme or url.netloc)
                    check.local_file(ROOT, doc.parent, unquote(url.path))


class Installer(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        root = Path(work.name).resolve()
        self.home = root / "codex home"
        self.target = self.home / "skills" / "design-library"
        self.repo = root / "checkout"
        self.source = self.repo / "skills" / "design-library"
        shutil.copytree(check.DEFAULT, self.source)
        stack = contextlib.ExitStack()
        self.addCleanup(stack.close)
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(CODEX_HOME=str(self.home), GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        stack.enter_context(patch.dict(os.environ, env, clear=True))
        stack.enter_context(patch.object(install, "ROOT", self.repo))
        stack.enter_context(patch.object(install, "DEFAULT", self.source))
        stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
        # No changes to the developer's Git config or actual Codex home.
        install.git("init", "--quiet")
        self.commit()
        install.install()

    def commit(self):
        install.git("add", "--force", "skills")
        install.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                    "-c", "commit.gpgSign=false", "-c", "core.hooksPath=/dev/null",
                    "commit", "-qm", "Test snapshot")

    def update_source(self):
        with (self.source / "catalog.md").open("a", encoding="utf-8") as stream:
            stream.write("\nAn additional example.\n")
        self.commit()

    def test_repeat_install_and_upgrade(self):
        install.install()
        self.assertEqual(install.snapshot(self.source), install.snapshot(self.target))
        self.update_source()
        install.install()
        self.assertEqual(install.snapshot(self.source), install.snapshot(self.target))
        self.assertEqual(list(self.home.glob(".design-stage-*")), [])

    def test_edited_installation(self):
        note = self.target / "catalog.md"
        note.write_text("Personal edits", encoding="utf-8")
        self.update_source()
        with self.assertRaisesRegex(ValueError, "Preserving"):
            install.install()
        self.assertEqual(note.read_text(encoding="utf-8"), "Personal edits")

    def test_uncommitted_source(self):
        (self.source / "draft.md").touch()
        with self.assertRaisesRegex(ValueError, "local changes"):
            install.install()
        self.assertFalse((self.target / "draft.md").exists())

    def test_tampered_source(self):
        (self.source / "licenses" / "Flexoki-LICENSE.txt").write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            install.install()

    def test_symlink_in_installation(self):
        (self.target / "shortcut").symlink_to(self.source)
        with self.assertRaisesRegex(ValueError, "Unexpected entry"):
            install.install()

    def test_interrupted_upgrade(self):
        original = install.snapshot(self.target)
        self.update_source()
        rename = Path.rename

        def interrupt(path, target):
            if path.name == "next":
                raise KeyboardInterrupt
            return rename(path, target)

        with patch.object(Path, "rename", interrupt), self.assertRaises(KeyboardInterrupt):
            install.install()
        self.assertEqual(install.snapshot(self.target), original)

    def test_failed_rollback_retains_backup(self):
        original = install.snapshot(self.target)
        self.update_source()
        rename = Path.rename

        def block_replacement(path, target):
            if target == self.target:
                raise OSError("Destination unavailable")
            return rename(path, target)

        with patch.object(Path, "rename", block_replacement), self.assertRaisesRegex(ValueError, "Recover it"):
            install.install()
        backup, = self.home.glob(".design-stage-*/previous")
        self.assertEqual(install.snapshot(backup), original)


if __name__ == "__main__":
    unittest.main()
