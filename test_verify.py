import copy
import json
from pathlib import Path
import unittest
from verify_a32 import make, verify

class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cert = make()
        cls.anchored = make(True)

    def test_unanchored(self):
        result = verify(self.cert)
        self.assertEqual((result["pool_size"], result["witness_size"], result["upper_bound_in_scope"]), (1082, 603, 603))
        self.assertEqual(result["minimum_distance"], 12)
        self.assertIsNone(result["global_upper_bound"])

    def test_anchored(self):
        result = verify(self.anchored)
        self.assertEqual((result["pool_size"], result["witness_size"], result["upper_bound_in_scope"]), (1036, 595, 595))
        self.assertGreater(result["distance_14_pairs"], 0)

    def test_shipped_unanchored_certificate(self):
        cert = json.loads((Path(__file__).parent / "examples/unanchored.json").read_text())
        result = verify(cert)
        self.assertEqual(result["pool_sha256"], "a338cc47c6a2d898f8ca4a9502230bc656b95821da2c2c66f4b42d86dae1ce3a")
        self.assertEqual((result["pool_size"], result["witness_size"], result["upper_bound_in_scope"]), (1082, 603, 603))
        self.assertTrue(result["exact_in_scope"])
        self.assertIsNone(result["global_upper_bound"])

    def test_shipped_anchored_certificate(self):
        cert = json.loads((Path(__file__).parent / "examples/anchored.json").read_text())
        result = verify(cert)
        self.assertTrue(cert["anchored"])
        self.assertEqual(result["pool_sha256"], "3b2ddd3300a3db0f81b38a4f44a57492b946ecd13c941b6d3f92f67bb5175f39")
        self.assertEqual((result["pool_size"], result["witness_size"], result["upper_bound_in_scope"]), (1036, 595, 595))
        self.assertTrue(result["exact_in_scope"])
        self.assertIsNone(result["global_upper_bound"])

    def test_shipped_certificate_wrong_scope_rejected(self):
        cert = json.loads((Path(__file__).parent / "examples/anchored.json").read_text())
        cert["anchored"] = False
        with self.assertRaises(ValueError):
            verify(cert)

    def test_duplicate_rejected(self):
        c = copy.deepcopy(self.cert)
        c["witness"].append(c["witness"][0])
        with self.assertRaises(ValueError):
            verify(c)

    def test_reused_matching_endpoint_rejected(self):
        c = copy.deepcopy(self.cert)
        c["matching"].append(c["matching"][0])
        with self.assertRaises(ValueError):
            verify(c)

    def test_bad_fingerprint_rejected(self):
        c = copy.deepcopy(self.cert)
        c["pool_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            verify(c)

    def test_missing_anchor_rejected(self):
        c = copy.deepcopy(self.anchored)
        c["witness"].remove("C52E81A7")
        with self.assertRaises(ValueError):
            verify(c)

    def test_smaller_matching_has_weaker_bound(self):
        c = copy.deepcopy(self.cert)
        c["matching"].pop()
        r = verify(c)
        self.assertFalse(r["exact_in_scope"])
        self.assertEqual(r["upper_bound_in_scope"], 604)

if __name__ == "__main__":
    unittest.main()
