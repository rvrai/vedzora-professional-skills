import unittest

def correct(value):
    return value >= 100

def mutant(value):
    return value > 100

def expectation_failures(function, cases):
    return sum(function(n) != expected for n, expected in cases)

class MutationDemo(unittest.TestCase):
    def test_survival_then_detection(self):
        original = [(99, False), (101, True)]
        strengthened = original + [(100, True)]
        self.assertEqual(expectation_failures(correct, original), 0)
        self.assertEqual(expectation_failures(mutant, original), 0)
        self.assertEqual(expectation_failures(correct, strengthened), 0)
        self.assertEqual(expectation_failures(mutant, strengthened), 1)

if __name__ == "__main__":
    unittest.main()
