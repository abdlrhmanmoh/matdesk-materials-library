import sys
import json
import tempfile
import unittest
from pathlib import Path
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from regression import pixels, pixel_delta, material_maps, load_catalog


class PixelRegressionTests(unittest.TestCase):
    def test_png_compression_is_not_a_regression(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            arr = np.arange(8 * 8 * 3, dtype=np.uint8).reshape(8, 8, 3)
            Image.fromarray(arr).save(p / "a.png", compress_level=0)
            Image.fromarray(arr).save(p / "b.png", compress_level=9)
            self.assertNotEqual((p / "a.png").read_bytes(), (p / "b.png").read_bytes())
            self.assertEqual(pixels(p / "a.png")[0], pixels(p / "b.png")[0])

    def test_one_low_bit_in_16bit_height_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            arr = np.full((8, 8), 30000, dtype=np.uint16)
            Image.fromarray(arr).save(p / "a.png")
            arr[2, 3] += 1
            Image.fromarray(arr).save(p / "b.png")
            ma, _ = pixels(p / "a.png")
            mb, _ = pixels(p / "b.png")
            self.assertEqual(ma["bit_depth"], 16)
            self.assertNotEqual(ma["pixel_sha256"], mb["pixel_sha256"])
            self.assertEqual(pixel_delta(p / "a.png", p / "b.png"), {
                "mean_abs_sample_diff": 0.015625,
                "max_abs_sample_diff": 1,
                "changed_pixel_fraction": 0.015625,
            })

    def test_extra_or_missing_map_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            Image.new("L", (8,8), 0).save(p / "height.png")
            Image.new("RGB", (8,8), (0,0,0)).save(p / "preview.png")
            self.assertEqual(set(material_maps(p, {"height"}, 8)), {"height"})
            with self.assertRaisesRegex(ValueError, "Map set mismatch"):
                material_maps(p, {"height", "opacity"}, 8)

    def test_wrong_dimensions_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            Image.new("L", (8,7), 0).save(p / "height.png")
            with self.assertRaisesRegex(ValueError, "expected 8x8"):
                material_maps(p, {"height"}, 8)


    def test_frozen_graph_and_latest_revision_are_distinct(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "qa").mkdir()
            mat = root / "materials" / "example"
            (mat / "revisions" / "v2").mkdir(parents=True)
            (mat / "material.matdesk").write_text("original")
            (mat / "revisions" / "v2" / "material.matdesk").write_text("revised")
            first = {"id": "example", "path": "materials/example", "graph": "material.matdesk",
                     "status": "approved"}
            current = dict(first, graph="revisions/v2/material.matdesk", regression_id="example@v2")
            (root / "approved-catalog.json").write_text(json.dumps([current]))
            (root / "qa/frozen-revisions.json").write_text(json.dumps([first]))
            catalog = load_catalog(root)
            self.assertEqual(set(catalog), {"example", "example@v2"})
            self.assertEqual(catalog["example"]["path"], "materials/example/material.matdesk")
            self.assertEqual(catalog["example@v2"]["path"], "materials/example/revisions/v2/material.matdesk")
            self.assertNotEqual(catalog["example"]["graph_sha256"], catalog["example@v2"]["graph_sha256"])
            self.assertEqual(catalog["example"]["family_id"], catalog["example@v2"]["family_id"])
            (root / "qa/frozen-revisions.json").write_text(json.dumps([current]))
            with self.assertRaisesRegex(ValueError, "Duplicate material ID"):
                load_catalog(root)

if __name__ == "__main__":
    unittest.main()
