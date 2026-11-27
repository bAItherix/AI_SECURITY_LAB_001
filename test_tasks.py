import unittest
from tasks import TASKS, LESSONS, public_tasks, check_answer

class TaskTests(unittest.TestCase):
    def test_all_lessons(self):
        self.assertEqual(len(TASKS),7)
        self.assertEqual(len(LESSONS),7)
        self.assertEqual(len({t['id'] for t in public_tasks()}),7)
        for t in public_tasks():
            self.assertTrue(all(t[k] for k in ('title','theory','exercise','hint','question')))
    def test_correct_answers(self):
        for i,q,h,a in TASKS:
            with self.subTest(task=i):
                self.assertEqual(check_answer(i,' '+a.swapcase()+' '),{'correct':True,'flag':f'BAI{{LAB001_{i}_VERIFIED}}'})
    def test_wrong_answers(self):
        for i,q,h,a in TASKS:
            self.assertEqual(check_answer(i,'incorrect'),{'correct':False,'flag':None})
    def test_invalid_inputs(self):
        for i,a in [('missing','x'),('T01',None),('T01','x'*129)]:
            with self.assertRaises(ValueError): check_answer(i,a)
