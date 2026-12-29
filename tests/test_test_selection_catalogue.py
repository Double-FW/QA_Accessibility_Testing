import importlib.util,json,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("selection",ROOT/"scripts/render_test_selection_catalogue.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class SelectionTests(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(mod.render(),(ROOT/mod.OUTPUT).read_text())
    def test_source_drift_fails(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d)
            for p in mod.PINS:(r/p).write_bytes((ROOT/p).read_bytes())
            (r/next(iter(mod.PINS))).write_text("changed")
            with self.assertRaisesRegex(ValueError,"Source changed"):mod.render(r)
    def test_not_exported(self):
        config=json.loads((ROOT/"huggingface/export-config.json").read_text())
        self.assertNotIn(mod.OUTPUT,config["files"])
        self.assertNotIn(mod.OUTPUT,config["required_files"])
