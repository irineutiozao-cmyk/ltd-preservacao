import tempfile
import unittest
from pathlib import Path

from tools.fmlb_inspect import inspect


class FmlbInspectorTests(unittest.TestCase):
    def test_invalid_signature(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.fmlb"
            p.write_bytes(b"NOPE" + bytes(256))
            result, records = inspect(p)
            self.assertFalse(result["valid_signature"])
            self.assertEqual(records, [])

    def test_reads_record_and_verifies_candidate_without_extracting(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.fmlb"
            data_start = 0x200
            buf = bytearray(data_start + 64)
            buf[:4] = b"_FML"
            buf[0x10:0x14] = (1).to_bytes(4, "little")
            buf[0x14:0x18] = data_start.to_bytes(4, "little")
            rec = bytearray(0x58)
            rec[:len(b"resource_test")] = b"resource_test"
            rec[0x40:0x44] = (0).to_bytes(4, "little")
            rec[0x44:0x48] = (32).to_bytes(4, "little")
            rec[0x4A:0x4C] = b">>"
            buf[0x3C:0x3C+0x58] = rec
            buf[data_start:data_start+32] = b"resource_test" + bytes(19)
            p.write_bytes(buf)
            result, records = inspect(p)
            self.assertEqual(result["records_declared"], 1)
            self.assertEqual(result["records_with_marker"], 1)
            self.assertEqual(records[0]["name"], "resource_test")
            self.assertIn(data_start, records[0]["verified_candidate_offsets"])\n            self.assertEqual(records[0]["offset_status"], "candidate_verified")
            self.assertEqual(len(p.read_bytes()), len(buf))


if __name__ == "__main__":
    unittest.main()
