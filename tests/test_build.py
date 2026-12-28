"""Regression tests for scripts/build.py. Run: python -m unittest discover tests"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import build


class CrimeanTatarLayouts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        groups, _ = build.discover()
        cls.lang = next(l for g in groups for l in g["langs"] if l["code"] == "crh")
        cls.latin, cls.cyrillic = (
            next(l for l in cls.lang["layouts"] if l["id"] == lid) for lid in ("crh", "crh-cyrl-3-rows")
        )

    def test_each_script_keeps_its_own_captions(self):
        for layout, space, ret, search in (
            (self.latin, "Ara", "Qayt", "Qıdır"),
            (self.cyrillic, "Ара", "Къайт", "Къыдыр"),
        ):
            with self.subTest(layout=layout["id"]):
                self.assertEqual((layout["space"], layout["ret"]), (space, ret))
                key_names = layout.get("keyNames", self.lang["keyNames"])
                self.assertEqual(key_names["return-alts"]["search"], search)

    def test_ipad_symbol_layers_are_populated(self):
        for layout in (self.latin, self.cyrillic):
            for layer in ("sym1", "sym2"):
                with self.subTest(layout=layout["id"], layer=layer):
                    self.assertEqual(len(layout["ipad9"][layer]), 3)
                    self.assertTrue(all(layout["ipad9"][layer]))

    def test_scripts_are_labelled(self):
        self.assertEqual(self.lang["name"], "Qırımtatarca")
        self.assertEqual((self.latin["label"], self.cyrillic["label"]), ("Латиница", "Кириллица"))


class KeyNamesFallback(unittest.TestCase):
    def test_shared_captions_fill_gaps(self):
        shared = {"space": "S", "return": "R", "return-alts": {"go": "G", "search": "Q"}}
        self.assertEqual(build.merge_key_names(shared, {}), shared)
        self.assertEqual(
            build.merge_key_names(shared, {"space": "X", "return-alts": {"go": "Y"}}),
            {"space": "X", "return": "R", "return-alts": {"go": "Y", "search": "Q"}},
        )


if __name__ == "__main__":
    unittest.main()
