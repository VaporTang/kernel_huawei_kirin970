import unittest
from stable_gate import classify, compare, warnings


class GateTests(unittest.TestCase):
    def check(self, before, after):
        return classify(b'@@ -1 +1 @@\n-old\n+new\n', 'a', 'b',
                        {'a': before, 'b': after}.__getitem__)

    def test_applied(self):
        self.assertEqual(self.check(b'old\n', b'new\n'), 'context')

    def test_prior_backport(self):
        self.assertEqual(self.check(b'new\n', b'new\n'), 'present')

    def test_missing(self):
        self.assertEqual(classify(b'', None, None, None), 'missing')

    def test_ambiguous(self):
        self.assertEqual(self.check(b'old\nold\n', b'new\n'), 'review')

    def test_drift(self):
        self.assertEqual(self.check(b'old\n', b'wrong\n'), 'review')

    def test_locations(self):
        self.assertEqual(warnings('a.c:3:4: warning: x'), warnings('a.c:9: warning: x'))

    def test_counts(self):
        self.assertTrue(warnings('warning: a\nwarning: a')-warnings('warning: a'))

    def test_swapped_warning(self):
        self.assertTrue(warnings('warning: new')-warnings('warning: old'))

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            compare('', '')


if __name__ == '__main__':
    unittest.main()
