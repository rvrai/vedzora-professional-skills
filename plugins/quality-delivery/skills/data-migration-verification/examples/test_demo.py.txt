import sqlite3
import unittest

class MigrationDemo(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE items(id INTEGER PRIMARY KEY, note TEXT)")
        self.db.executemany("INSERT INTO items VALUES (?, ?)",[(1,None),(3,"example")])
        self.db.commit()
    def test_preservation(self):
        before=self.db.execute("SELECT id,note FROM items ORDER BY id").fetchall()
        self.db.execute("ALTER TABLE items ADD COLUMN status TEXT NOT NULL DEFAULT 'pending'")
        after=self.db.execute("SELECT id,note,status FROM items ORDER BY id").fetchall()
        self.assertEqual([r[:2] for r in after],before)
        self.assertEqual([r[2] for r in after],["pending","pending"])
        self.assertEqual(self.db.execute("PRAGMA integrity_check").fetchone()[0],"ok")
    def test_transaction_rollback(self):
        self.db.execute("BEGIN")
        self.db.execute("ALTER TABLE items ADD COLUMN status TEXT")
        with self.assertRaises(sqlite3.OperationalError):
            self.db.execute("ALTER TABLE items ADD COLUMN note TEXT")
        self.db.rollback()
        fields=[r[1] for r in self.db.execute("PRAGMA table_info(items)")]
        self.assertEqual(fields,["id","note"])
        self.assertEqual(self.db.execute("SELECT count(*) FROM items").fetchone()[0],2)

if __name__ == "__main__":
    unittest.main()
