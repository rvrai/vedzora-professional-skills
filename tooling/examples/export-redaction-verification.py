"""Original synthetic local demonstrations; no production redaction claim, external data or paid calls.
Optional installed libraries reportlab, pypdf, openpyxl; not bundled or auto-installed.
"""
from pathlib import Path
import hashlib,json,tempfile,zipfile,sys
from reportlab.pdfgen import canvas
from pypdf import PdfReader
from openpyxl import Workbook,load_workbook
from openpyxl.comments import Comment

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pdf(path,secret=None,mask=False):
 c=canvas.Canvas(str(path),pagesize=(300,200));c.drawString(25,160,'Public amount 30')
 if secret:
  c.setSubject(secret);c.drawString(25,130,secret)
  if mask:c.setFillColorRGB(0,0,0);c.rect(20,122,245,22,stroke=0,fill=1)
 c.save()
def inspect_pdf(p):
 r=PdfReader(p);return '\n'.join(page.extract_text() or '' for page in r.pages),str(r.metadata or {}),list(r.attachments.keys())
def inspect_xml(p):
 with zipfile.ZipFile(p) as z:return b'\n'.join(z.read(n) for n in z.namelist() if n.endswith(('.xml','.rels')))
with tempfile.TemporaryDirectory() as d:
 p=Path(d);results=[]
 a=p/'masked.pdf';b=p/'allowlisted.pdf';marker='SYNTH-PDF-HIDDEN-27';pdf(a,marker,True);before=digest(a);pdf(b)
 txt,meta,_=inspect_pdf(a);clean,cm,ca=inspect_pdf(b)
 assert marker in txt and marker in meta and marker not in clean and marker not in cm and not ca and 'Public amount 30' in clean and digest(a)==before
 results.append({'case':'RED-PDF-01/02 partial','status':'PASS','scope':'extracted text/metadata/attachment-name check and clean reconstruction; visual/OCR/incremental-object recovery Not Run'})
 x=p/'source.xlsx';y=p/'allowlisted.xlsx';m='SYNTH-XLSX-HIDDEN-41';wb=Workbook();w=wb.active;w.title='Public';w.append(['amount']);w.append([30]);h=wb.create_sheet('Hidden');h.sheet_state='hidden';h['A1']=m;w['A2'].comment=Comment(m,'Synthetic');w['B2']='=Hidden!A1';wb.save(x);before=digest(x)
 cleanwb=Workbook();w=cleanwb.active;w.title='Public';w.append(['amount']);w.append([30]);cleanwb.save(y)
 wb2=load_workbook(y,data_only=False);assert m.encode() in inspect_xml(x) and m.encode() not in inspect_xml(y) and wb2.sheetnames==['Public'] and list(wb2.active.values)==[('amount',),(30,)] and digest(x)==before
 results.append({'case':'RED-XLSX-01/02 partial','status':'PASS','scope':'hidden sheet/comment/formula versus rebuilt values-only workbook, XML package/expected cell inspection; pivot/cache/embedded variants and independent Office GUI Not Run'})
 raw={'records':[{'amount':30,'private':{'id':'SYNTH-DATA-HIDDEN-53'},'context':'rare'}]};out={'records':[{'amount':r['amount']} for r in raw['records']]};assert out=={'records':[{'amount':30}]} and 'SYNTH-DATA-HIDDEN-53' not in json.dumps(out)
 results.append({'case':'RED-DATA-01 partial','status':'PASS','scope':'exact nested-field allowlist/count/value; contextual re-identification/recipient decision Not Run'})
 print(json.dumps({'status':'local synthetic demonstrations only','cases':results},indent=2))
