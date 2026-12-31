import unittest
from gate import evaluate, REQUIRED

class GateTests(unittest.TestCase):
    def test_pass(self):
        self.assertEqual(evaluate(dict.fromkeys(REQUIRED, "+")), "+")
    def test_missing(self):
        self.assertEqual(evaluate({}), "0")
    def test_block(self):
        self.assertEqual(evaluate({"integrity": "-"}), "-")
    def test_invalid(self):
        self.assertEqual(evaluate([]), "0")
    def test_unknown(self):
        self.assertEqual(evaluate(dict.fromkeys(REQUIRED, True)), "0")
