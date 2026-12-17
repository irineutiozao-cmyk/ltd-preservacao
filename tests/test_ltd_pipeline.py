import tempfile
import unittest
from pathlib import Path

from tools.ltd_pipeline import inspect_fmlb, inspect_text_fml, inventory, sha256_file


class PipelineTests(unittest.TestCase):
    def test_sha256(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "x.bin"
            p.write_bytes(b"abc")
            self.assertEqual(sha256_file(p), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")

    def test_fml_directives_and_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.fml"
            p.write_bytes(b"#material\\n#particle\\nhi_BugsBunny anim_run")
            result = inspect_text_fml(p)
            self.assertEqual(result["directives"], {"material": 1, "particle": 1})
            self.assertGreaterEqual(result["references"], 1)

    def test_fmlb_rejects_non_signature(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.fmlb"
            p.write_bytes(b"NOPE" + bytes(128))
            self.assertFalse(inspect_fmlb(p)["valid_signature"])

    def test_inventory_and_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "source"
            root.mkdir()
            (root / "a.bin").write_bytes(b"same")
            (root / "b.bin").write_bytes(b"same")
            out = Path(tmp) / "out"
            result = inventory(root, out)
            self.assertEqual(result["files"], 2)
            self.assertEqual(result["duplicate_groups"], 1)
            self.assertTrue((out / "files.jsonl").exists())
            self.assertEqual(result["status"], "AUDIT_OK")


if __name__ == "__main__":
    unittest.main()
