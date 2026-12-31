import unittest
from decimal import Decimal as D

def allocate(direct, shared, weights, unknown):
    total_weight=sum(weights.values())
    if total_weight<=0 or any(w<0 for w in weights.values()):
        raise ValueError("invalid allocation weights")
    if set(direct)!=set(weights):
        raise ValueError("owner mismatch")
    allocation={k:direct[k]+shared*D(weights[k])/D(total_weight) for k in direct}
    return allocation,unknown

class AllocationDemo(unittest.TestCase):
    def test_reconcile(self):
        owners,unknown=allocate({"A":D("100"),"B":D("200")},D("60"),{"A":1,"B":2},D("20"))
        self.assertEqual(owners,{"A":D("120"),"B":D("240")})
        self.assertEqual(sum(owners.values())+unknown,D("380"))
    def test_missing_owner(self):
        with self.assertRaises(ValueError):
            allocate({"A":D("100")},D("60"),{"B":1},D("20"))
if __name__=="__main__":unittest.main()
