import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLES = os.path.join(ROOT, "skills", "drawio-skill", "styles")


def source_errors(preset, schema):
    """Check preset['source'] against the schema's source definition (stdlib only)."""
    spec = schema["properties"]["source"]
    src = preset["source"]
    errors = [k for k in src if k not in spec["properties"]]
    allowed = spec["properties"]["type"]["enum"]
    if src.get("type") not in allowed:
        errors.append(f"source.type {src.get('type')!r} not in {allowed}")
    return errors


class TestPresetSourceType(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(STYLES, "schema.json"), encoding="utf-8") as fh:
            self.schema = json.load(fh)
        default = os.path.join(STYLES, "built-in", "default.json")
        with open(default, encoding="utf-8") as fh:
            self.preset = json.load(fh)

    def _with_type(self, t):
        p = dict(self.preset)
        p["source"] = {
            "type": t,
            "path": "https://example.com",
            "extracted_at": "2026-12-04",
        }
        return p

    def test_design_source_types_accepted(self):
        for t in ("url", "folder", "skill"):
            self.assertEqual(source_errors(self._with_type(t), self.schema), [], t)

    def test_unknown_source_type_rejected(self):
        self.assertTrue(source_errors(self._with_type("ftp"), self.schema))
