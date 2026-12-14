"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def resolutions(path, name):
    def walk(tree):
        for key, package in tree.get("dependencies", {}).items():
            if key == name:
                yield package["version"]
            yield from walk(package)
    return list(walk(json.loads((ROOT / path).read_text(encoding="utf-8"))))


class DependencySecurity(unittest.TestCase):
    def test_json5(self):
        values = resolutions("website/package-lock.json", "json5")
        self.assertTrue(values, "Missing json5")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.2.3"))

    def test_docusaurus(self):
        values = resolutions("website/package-lock.json", "docusaurus")
        self.assertTrue(values, "Missing docusaurus")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.14.7"))

    def test_express(self):
        values = resolutions("website/package-lock.json", "express")
        self.assertTrue(values, "Missing express")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.18.2"))

    def test_qs(self):
        values = resolutions("website/package-lock.json", "qs")
        self.assertTrue(values, "Missing qs")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.5.3"))

    def test_path_parse(self):
        values = resolutions("website/package-lock.json", "path-parse")
        self.assertTrue(values, "Missing path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_set_getter(self):
        values = resolutions("website/package-lock.json", "set-getter")
        self.assertTrue(values, "Missing set-getter")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.1.1"))

    def test_lodash(self):
        values = resolutions("website/package-lock.json", "lodash")
        self.assertTrue(values, "Missing lodash")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.17.21"))

    def test_highlight_js(self):
        values = resolutions("website/package-lock.json", "highlight.js")
        self.assertTrue(values, "Missing highlight.js")
        for value in values:
            self.assertGreaterEqual(version(value), version("9.18.5"))

    def test_mixin_deep(self):
        values = resolutions("website/package-lock.json", "mixin-deep")
        self.assertTrue(values, "Missing mixin-deep")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.3.2"))

    def test_removed_dependencies(self):
        for name in ("ua-parser-js", "stringstream"):
            with self.subTest(package=name):
                self.assertEqual(resolutions("website/package-lock.json", name), [])

if __name__ == "__main__":
    unittest.main()
