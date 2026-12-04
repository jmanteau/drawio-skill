#!/usr/bin/env python3
"""Checks for the starter templates in skills/drawio-skill/templates.

The conventions are documented in templates/README.md: every template
validates strictly, stays within the vertex budget its type reference
declares, uses only default-palette colours (so restyle.py re-themes it), and
is linked from the selection guide in references/diagram-types.md.
"""

import glob
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "drawio-skill")
TEMPLATES = os.path.join(SKILL, "templates")
GUIDE = os.path.join(SKILL, "references", "diagram-types.md")
TYPE_REFS = sorted(glob.glob(os.path.join(SKILL, "references", "types", "*.md")))

BUDGET_LINE = re.compile(r"^- `(templates/[\w./-]+)` \(vertex budget: (\d+)\)", re.M)
TEMPLATE_PATH = re.compile(r"`(templates/[\w./-]+\.(?:drawio|json))`")
COLOUR_KEYS = (
    "fillColor",
    "strokeColor",
    "fontColor",
    "gradientColor",
    "swimlaneFillColor",
)
NEUTRAL_COLOURS = {"none", "#ffffff", "#000000", "#333333"}
GENERATORS = {"sequence": "seqlayout.py", "c4": "c4.py"}


def load_validate():
    path = os.path.join(SKILL, "scripts", "validate.py")
    spec = importlib.util.spec_from_file_location("validate", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def template_files():
    return sorted(glob.glob(os.path.join(TEMPLATES, "**", "*.drawio"), recursive=True))


def rel(path):
    return os.path.relpath(path, SKILL).replace(os.sep, "/")


def guide_section():
    """The selection-guide part of diagram-types.md (before the first preset)."""
    text = read(GUIDE)
    start = text.index("## Selection guide")
    end = text.index("\n## ", start + 1)
    return text[start:end]


def declared_budgets():
    """templates/... path -> (vertex budget, reference file) across all references."""
    budgets = {}
    for ref in [GUIDE] + TYPE_REFS:
        for path, budget in BUDGET_LINE.findall(read(ref)):
            budgets.setdefault(path, []).append((int(budget), rel(ref)))
    return budgets


def palette_colours():
    preset = json.loads(read(os.path.join(SKILL, "styles", "built-in", "default.json")))
    colours = set(NEUTRAL_COLOURS)
    for pair in preset["palette"].values():
        colours.update(v.lower() for v in pair.values())
    return colours


def style_colours(style):
    for part in (style or "").split(";"):
        key, _, value = part.partition("=")
        if key in COLOUR_KEYS and value:
            yield key, value.lower()


def is_generated(path):
    return os.path.isfile(os.path.splitext(path)[0] + ".json")


class TestTemplates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validate = load_validate()
        cls.templates = template_files()

    def test_templates_exist(self):
        self.assertTrue(self.templates, "no templates found")

    def test_templates_validate_strictly(self):
        for path in self.templates:
            with self.subTest(template=rel(path)):
                root = ET.parse(path).getroot()
                pages = root.findall("diagram") or [root]
                findings = []
                for page in pages:
                    errors, warns = self.validate.check_page(page)
                    findings += errors + warns
                self.assertEqual(
                    [], [f"[{f['code']}] {f['message']}" for f in findings]
                )

    def test_vertex_count_within_declared_budget(self):
        budgets = declared_budgets()
        for path in self.templates:
            key = rel(path)
            with self.subTest(template=key):
                self.assertIn(
                    key, budgets, "no '(vertex budget: N)' line in any type reference"
                )
                self.assertEqual(
                    1,
                    len(budgets[key]),
                    f"budget declared more than once: {budgets[key]}",
                )
                budget, ref = budgets[key][0]
                count = sum(
                    1 for c in ET.parse(path).iter("mxCell") if c.get("vertex") == "1"
                )
                self.assertLessEqual(count, budget, f"over the budget in {ref}")

    def test_colours_come_from_default_palette(self):
        allowed = palette_colours()
        for path in self.templates:
            if is_generated(path):
                continue  # efficiency: generator output carries the generator's own styles
            with self.subTest(template=rel(path)):
                bad = sorted(
                    {
                        f"{cell.get('id')}: {key}={value}"
                        for cell in ET.parse(path).iter("mxCell")
                        for key, value in style_colours(cell.get("style"))
                        if value not in allowed
                    }
                )
                self.assertEqual([], bad)

    def test_every_template_is_in_the_guide(self):
        linked = set(TEMPLATE_PATH.findall(guide_section()))
        for path in self.templates:
            with self.subTest(template=rel(path)):
                self.assertIn(rel(path), linked)

    def test_every_guide_and_budget_link_resolves(self):
        links = set(TEMPLATE_PATH.findall(guide_section())) | set(declared_budgets())
        missing = sorted(p for p in links if not os.path.isfile(os.path.join(SKILL, p)))
        self.assertEqual([], missing)

    def test_type_reference_links_resolve(self):
        text = guide_section()
        refs = set(re.findall(r"`(references/types/[\w.-]+\.md)`", text))
        missing = sorted(r for r in refs if not os.path.isfile(os.path.join(SKILL, r)))
        self.assertEqual([], missing)
        for ref in TYPE_REFS:
            with self.subTest(reference=rel(ref)):
                self.assertIn(
                    rel(ref), refs, "type reference not linked from the guide"
                )

    def test_generator_inputs_reproduce_their_drawio(self):
        for prefix, script in GENERATORS.items():
            for src in sorted(glob.glob(os.path.join(TEMPLATES, prefix + "*.json"))):
                with self.subTest(input=rel(src)):
                    with tempfile.TemporaryDirectory() as tmp:
                        out = os.path.join(tmp, "out.drawio")
                        proc = subprocess.run(
                            [
                                sys.executable,
                                os.path.join(SKILL, "scripts", script),
                                src,
                                "-o",
                                out,
                            ],
                            capture_output=True,
                            text=True,
                            timeout=60,
                        )
                        self.assertEqual(0, proc.returncode, proc.stderr)
                        check = subprocess.run(
                            [
                                sys.executable,
                                os.path.join(SKILL, "scripts", "validate.py"),
                                out,
                                "--strict",
                            ],
                            capture_output=True,
                            text=True,
                            timeout=60,
                        )
                        self.assertEqual(0, check.returncode, check.stdout)
                        committed = os.path.splitext(src)[0] + ".drawio"
                        self.assertTrue(os.path.isfile(committed))
                        self.assertEqual(
                            read(committed),
                            read(out),
                            "committed .drawio differs from generator output",
                        )


if __name__ == "__main__":
    unittest.main()
