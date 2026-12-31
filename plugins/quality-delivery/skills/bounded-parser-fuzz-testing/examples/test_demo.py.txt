import random
import re
import unittest

def parse_number(data):
    if len(data)>24 or not re.fullmatch(rb"[0-9]{1,5}",data):
        raise ValueError("invalid synthetic number")
    return int(data)

class BoundedParserDemo(unittest.TestCase):
    def test_valid_and_invalid(self):
        for raw, expected in [(b"0",0),(b"42",42),(b"99999",99999)]:
            self.assertEqual(parse_number(raw),expected)
        for raw in [b"",b"1,2",b"123456",b"1 2",b"a",bytes([160])]:
            with self.assertRaises(ValueError):parse_number(raw)
    def test_seeded_benign_corpus(self):
        rng=random.Random(31)
        alphabet=b"0123456789xyz ,\n"
        for _ in range(200):
            raw=bytes(rng.choice(alphabet) for _ in range(rng.randrange(25)))
            valid=1<=len(raw)<=5 and all(48<=c<=57 for c in raw)
            if valid:self.assertEqual(parse_number(raw),int(raw))
            else:
                with self.assertRaises(ValueError):parse_number(raw)

if __name__ == "__main__":
    unittest.main()
