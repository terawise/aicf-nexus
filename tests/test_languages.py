"""Check the two reading paths and their shared rule identifiers."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def links(page):
    return re.findall(r"\]\(([^)]+)\)", page)


def pairs():
    for line in read("LANGUAGES.md").splitlines():
        if line.startswith("| ["):
            en, zh = links(line)
            yield ROOT / en, ROOT / zh


class TestLanguages(unittest.TestCase):
    def test_reciprocal_language_links(self):
        pages = list(pairs())
        self.assertEqual(len(pages), 27)
        self.assertEqual(len({p for pair in pages for p in pair}), 54)
        for en, zh in pages:
            for src, dst in ((en, zh), (zh, en)):
                nav = read(src).splitlines()[2]
                self.assertIn(dst, [(src.parent / path).resolve() for path in links(nav)], src)

    def test_internal_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts or "build" in path.parts:
                continue
            for link in links(read(path)):
                if link.startswith("https://"):
                    continue
                dest = (path.parent / link.split("#")[0]).resolve()
                self.assertIn(ROOT, dest.parents, path)
                self.assertTrue(dest.exists(), (path, link))

    def test_rules_match(self):
        original = json.loads(read("aicf_reference/catalog.json"))
        labels = json.loads(read("docs/labels.en.json"))
        self.assertEqual(labels.keys(), original.keys())
        en, zh = read("docs/catalog.en.md"), read("docs/catalog.md")
        for group, items in original.items():
            self.assertEqual(list(items), list(labels[group]))
            for key, item in items.items():
                suffix = ""
                if group == "screen":
                    suffix = f" {str(item['expected']).lower()} | {item['mismatch']} |"
                    item = item["question"]
                for label, guide in ((labels[group][key], en), (item, zh)):
                    self.assertIn(f"| {key} | {label} |{suffix}", guide)

    def test_structure_and_safety_ids(self):
        for en, zh in pairs():
            if en.parent.name != "docs" or not en.name.startswith("0"):
                continue
            for pattern in [r"^## (\d+)\.", r"^\| (INV-\d+|HS-\d+) \|"]:
                self.assertEqual(re.findall(pattern, read(en), re.M),
                                 re.findall(pattern, read(zh), re.M), en)
        for language in ["", ".en"]:
            guide = read(f"docs/06_VITAL_AI{language}.md")
            self.assertEqual(len(re.findall(r"^\| INV-\d+ \|", guide, re.M)), 14)
            guide = read(f"docs/02_GRACE_AI{language}.md")
            self.assertEqual(len(re.findall(r"^\| HS-\d+ \|", guide, re.M)), 11)

    def test_template_directory(self):
        index = read("templates/README.md")
        templates = set((ROOT / "templates").glob("*.md")) - {ROOT / "templates/README.md"}
        self.assertEqual(len(templates), 12)
        for path in templates:
            self.assertIn(path.name, links(index))
            title = read(path).splitlines()[0]
            self.assertRegex(title, "[A-Za-z]")
            self.assertRegex(title, "[一-龥]")
