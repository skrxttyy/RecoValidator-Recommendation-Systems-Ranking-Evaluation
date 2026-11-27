import unittest
from recovalidator.core import *

class RankingTests(unittest.TestCase):
    def test_known_ranking(self):
        result = ranking_metrics(['x', 'b', 'a'], ['a', 'b'], 2)
        self.assertEqual(result['recall'], .5)
        self.assertEqual(result['mrr'], .5)
        self.assertAlmostEqual(result['ndcg'], (1 / math.log2(3)) / (1 + 1 / math.log2(3)))

    def test_duplicates_rejected(self):
        with self.assertRaises(ValueError):
            ranking_metrics(['a', 'a'], ['a'], 2)
