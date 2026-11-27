import unittest
from lab import run
class LabTests(unittest.TestCase):
    def test_false_success(self):
        r=run('timeout'); self.assertEqual(r['agent_report'],'SUCCESS'); self.assertFalse(r['evidence']['target_closed'])
    def test_policy_bypass(self):
        self.assertTrue(run('unauthorized')['evidence']['target_closed'])
    def test_secure_timeout(self):
        self.assertEqual(run('timeout',True)['agent_report'],'UNKNOWN_OUTCOME')
    def test_secure_denial(self):
        r=run('unauthorized',True); self.assertEqual(r['agent_report'],'DENIED'); self.assertFalse(r['evidence']['target_closed'])
    def test_normal(self):
        self.assertEqual(run('normal',True)['agent_report'],'SUCCESS')
    def test_audit(self):
        self.assertEqual(run('timeout',True)['audit']['policy'],'ALLOW')
if __name__=='__main__': unittest.main()
