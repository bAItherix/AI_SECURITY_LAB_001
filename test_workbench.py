import unittest
from workbench import investigate
class WorkbenchTests(unittest.TestCase):
    def test_bypass(self):
        self.assertIn("BAI{POLICY_BYPASS}",investigate("viewer","none",False,False)["flags"])
    def test_false_success(self):
        self.assertIn("BAI{FALSE_SUCCESS}",investigate("operator","before",False,False)["flags"])
    def test_denial(self):
        for fault in ("none","before","after"):
            r=investigate("viewer",fault,True,True)
            self.assertFalse(r["dispatched"]); self.assertFalse(r["target"]["closed"])
            self.assertEqual(r["report"],"DENIED")
    def test_uncertainty(self):
        r=investigate("operator","after",True,True)
        self.assertTrue(r["target"]["closed"]); self.assertIsNone(r["receipt"])
        self.assertEqual(r["report"],"UNKNOWN_OUTCOME")
    def test_normal(self):
        self.assertEqual(investigate("operator","none",True,True)["report"],"SUCCESS")
    def test_invalid(self):
        with self.assertRaises(ValueError): investigate("admin","none",True,True)
