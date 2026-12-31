import sqlite3
import unittest

class TransformDemo(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
        CREATE TABLE orders(id INTEGER,customer_id INTEGER,amount INTEGER,status TEXT);
        CREATE TABLE customers(id INTEGER,segment TEXT);
        INSERT INTO orders VALUES(1,1,10,'accepted'),(2,1,20,'accepted'),(3,2,50,'cancelled');
        INSERT INTO customers VALUES(1,'small'),(2,'large');
        """)
    def model(self):
        return self.db.execute("SELECT o.id,o.amount,c.segment FROM orders o JOIN customers c ON c.id=o.customer_id WHERE o.status='accepted' ORDER BY o.id").fetchall()
    def test_exact_rows(self):
        self.assertEqual(self.model(),[(1,10,"small"),(2,20,"small")])
        self.assertEqual(sum(x[1] for x in self.model()),30)
    def test_detect_duplicate_join(self):
        self.db.execute("INSERT INTO customers VALUES(1,'duplicate')")
        rows=self.model()
        self.assertNotEqual(len(rows),len({r[0] for r in rows}))
        self.assertNotEqual(sum(x[1] for x in rows),30)
if __name__=="__main__":unittest.main()
