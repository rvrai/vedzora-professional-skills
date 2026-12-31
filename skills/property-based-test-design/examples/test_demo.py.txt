import random
import unittest

def normalize(values):
    return sorted(set(n for n in values if n >= 0))

def incorrect(values):
    return sorted(n for n in values if n >= 0)

class PropertyDemo(unittest.TestCase):
    def test_seeded_invariants(self):
        rng = random.Random(31)
        corpus = [[], [0], [0, 0], [-2, 2, 2]]
        corpus += [[rng.randint(-9, 9) for _ in range(rng.randint(0, 12))] for _ in range(100)]
        for inputs in corpus:
            out = normalize(inputs)
            self.assertEqual(set(out), {n for n in inputs if n >= 0})
            self.assertTrue(all(a < b for a, b in zip(out, out[1:])))
            self.assertEqual(normalize(out), out)
    def test_negative_control(self):
        out = incorrect([0, 0, 2])
        self.assertFalse(all(a < b for a, b in zip(out, out[1:])))

if __name__ == "__main__":
    unittest.main()
