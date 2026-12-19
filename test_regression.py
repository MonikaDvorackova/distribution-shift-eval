import unittest
from main import metrics
class Regression(unittest.TestCase):
    def test_invalid(self):
        for y,p in [(2,.5),(0,-.1),(1,float('nan'))]:
            with self.assertRaises(ValueError): metrics([{'y':y,'p':p}])
    def test_valid(self):
        self.assertEqual(metrics([{'y':1,'p':1}])['accuracy'],1)
