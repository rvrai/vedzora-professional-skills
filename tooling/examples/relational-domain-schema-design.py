import sqlite3
import unittest

class RelationalDemo(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.db.execute("PRAGMA foreign_keys=ON")
        self.addCleanup(self.db.close)
        self.db.executescript("""
        CREATE TABLE branch(tenant_id INTEGER,id INTEGER, PRIMARY KEY(tenant_id,id));
        CREATE TABLE invoice(tenant_id INTEGER,id INTEGER,branch_id INTEGER NOT NULL,
          number TEXT NOT NULL,PRIMARY KEY(tenant_id,id),UNIQUE(tenant_id,number),
          FOREIGN KEY(tenant_id,branch_id) REFERENCES branch(tenant_id,id));
        INSERT INTO branch VALUES(1,10),(2,20);
        """)
    def test_allowed_and_scope(self):
        self.db.execute("INSERT INTO invoice VALUES(1,1,10,'INV-1')")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO invoice VALUES(1,2,20,'INV-2')")
        self.db.execute("INSERT INTO invoice VALUES(2,1,20,'INV-1')")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM invoice").fetchone()[0],2)
    def test_duplicate_in_tenant(self):
        self.db.execute("INSERT INTO invoice VALUES(1,1,10,'INV-1')")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO invoice VALUES(1,2,10,'INV-1')")
if __name__=="__main__":unittest.main()
