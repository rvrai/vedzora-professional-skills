"""Synthetic example checks only; not a native/model/provider eval suite."""
import unittest, hashlib
from decimal import Decimal
from urllib.parse import urlparse
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from io import BytesIO
import fitz
from docx import Document
from jsonschema import Draft202012Validator

class FixtureChecks(unittest.TestCase):
    def test_sitemap_public_only(self):
        rows=[
            ("https://example.invalid/a",200,True,"https://example.invalid/a"),
            ("https://example.invalid/draft",403,False,None),
            ("https://example.invalid/a?ref=x",200,True,"https://example.invalid/a"),
            ("https://example.invalid/old",301,True,"https://example.invalid/a"),
        ]
        got=[url for url,status,public,canonical in rows if public and status==200 and canonical==url and urlparse(url).scheme=="https"]
        self.assertEqual(got,["https://example.invalid/a"])
    def test_structured_product_fields(self):
        visible={"price":"125.00","priceCurrency":"INR","availability":"https://schema.org/InStock"}
        markup={"price":"125.00","priceCurrency":"INR","availability":"https://schema.org/InStock"}
        self.assertEqual(markup,visible)
        false={**markup,"aggregateRating":{"ratingValue":5}}
        self.assertNotEqual(false,visible)
        self.assertNotIn("aggregateRating",visible)
    def test_plan_price_math(self):
        seats=Decimal(3); months=Decimal(12)
        self.assertEqual(Decimal(10)*seats*months,Decimal(360))
        self.assertEqual(Decimal(12)*seats*months,Decimal(432))
        quote_only=None
        self.assertIsNone(quote_only)
    def test_inventory_balance_and_duplicate(self):
        events=[("receipt-a",5),("dispatch-b",-3),("receipt-a",5)]
        ledger={}
        for identifier,amount in events:
            if identifier in ledger: self.assertEqual(ledger[identifier],amount)
            else: ledger[identifier]=amount
        on_hand=10+sum(ledger.values())
        self.assertEqual(on_hand,12); self.assertEqual(on_hand-4-1,7)
    def test_variant_identity_duplicate(self):
        variants=[("red-m","SKU-RM"),("blue-m","SKU-BM"),("red-l","SKU-RM")]
        sku=[x[1] for x in variants]
        self.assertNotEqual(len(sku),len(set(sku)))
    def test_redaction_actual_pdf(self):
        marker="SYNTHETIC-SECRET-123"
        doc=fitz.open(); page=doc.new_page(); page.insert_text((70,80),marker); page.insert_text((70,120),"PUBLIC SAMPLE")
        original=doc.tobytes(); original_sha=hashlib.sha256(original).hexdigest(); doc.close()
        # Opaque drawing does not remove searchable content.
        mask=fitz.open(stream=original,filetype="pdf")
        bounds=mask[0].search_for(marker)[0]
        mask[0].draw_rect(bounds,color=(0,0,0),fill=(0,0,0),overlay=True)
        masked=mask.tobytes(); mask.close()
        with fitz.open(stream=masked,filetype="pdf") as m: self.assertIn(marker,m[0].get_text())
        # Apply actual redaction and compact output; check exact synthetic string.
        clean=fitz.open(stream=original,filetype="pdf")
        clean[0].add_redact_annot(clean[0].search_for(marker)[0],fill=(0,0,0)); clean[0].apply_redactions()
        sanitized=clean.tobytes(garbage=4,deflate=True); clean.close()
        with fitz.open(stream=sanitized,filetype="pdf") as out:
            self.assertNotIn(marker,out[0].get_text())
            self.assertIn("PUBLIC SAMPLE",out[0].get_text())
            self.assertEqual(out.page_count,1)
        self.assertNotIn(marker.encode(),sanitized)
        self.assertEqual(hashlib.sha256(original).hexdigest(),original_sha)
    def test_document_text_conversion_fixture(self):
        # Demonstrates authored text/table extraction parity, not PDF exporter fidelity.
        d=Document();d.add_heading("SAMPLE",0);table=d.add_table(rows=1,cols=2);table.cell(0,0).text="Widget";table.cell(0,1).text="125"
        blob=BytesIO();d.save(blob);blob.seek(0)
        opened=Document(blob)
        self.assertEqual(opened.paragraphs[0].text,"SAMPLE")
        self.assertEqual([x.text for x in opened.tables[0].rows[0].cells],["Widget","125"])
    def test_extraction_unknown_currency(self):
        schema={"type":"object","properties":{"amount":{"type":"integer"},"currency":{"type":["string","null"]},"source_page":{"type":"integer","minimum":1}},"required":["amount","currency","source_page"],"additionalProperties":False}
        val=Draft202012Validator(schema); val.validate({"amount":125,"currency":None,"source_page":1})
        self.assertFalse(val.is_valid({"amount":"125","currency":"INR","source_page":1}))
        self.assertFalse(val.is_valid({"amount":125,"source_page":1}))
    def test_calendar_dst_ambiguous_time(self):
        z=ZoneInfo("America/New_York")
        a=datetime(2026,11,1,1,30,tzinfo=z,fold=0)
        b=datetime(2026,11,1,1,30,tzinfo=z,fold=1)
        self.assertEqual((b.astimezone(timezone.utc)-a.astimezone(timezone.utc)).total_seconds(),3600)
    def test_calendar_conflict_boundary(self):
        busy=(10*60,10*60+30)
        self.assertTrue(10*60+15<busy[1] and busy[0]<10*60+45)
        self.assertFalse(10*60+30<busy[1] and busy[0]<11*60)
if __name__=="__main__":unittest.main()
