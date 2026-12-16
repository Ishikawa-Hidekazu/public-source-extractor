import json
from pathlib import Path
import runpy
import unittest
import jsonschema


class CurrentSamples(unittest.TestCase):
    def test_regeneration_and_notices(self):
        root = Path(__file__).resolve().parents[1]
        generate = runpy.run_path(str(root / "examples/generate_current_samples.py"))["generate"]
        for mode, suffix in (("json", "json"), ("markdown", "md")):
            rendered = generate(mode)
            self.assertEqual(rendered, (root / f"examples/example-report-0.1.3.{suffix}").read_text())
            if mode == "json":
                schema = json.loads((root / "schemas/output-v0.1.schema.json").read_text())
                jsonschema.Draft202012Validator(schema).validate(json.loads(rendered))
                self.assertIn("content_unverified", [w["code"] for w in json.loads(rendered)["warnings"]])
            else:
                self.assertIn('content_verification: "unverified"', rendered)
