from market_sizing import size
import unittest
class TestSizing(unittest.TestCase):
    def test_base(self): self.assertEqual(size(120,60,.25),1800)
    def test_zero(self): self.assertEqual(size(0,60),0)
    def test_full(self): self.assertEqual(size(10,5),50)
    def test_negative(self):
        with self.assertRaises(ValueError): size(-1, 5)
    def test_penetration(self):
        with self.assertRaises(ValueError): size(1,5,1.1)
    def test_profit(self):
        with self.assertRaises(ValueError): size(1,-5)
