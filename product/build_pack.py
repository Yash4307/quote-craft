"""Build the private Gumroad download from the local Markdown master."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from io import BytesIO
import re
from xml.sax.saxutils import escape

from docx import Document
from docx.shared import Pt, RGBColor
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

root = Path(__file__).resolve().parent
base = "Freelance-Proposal-Starter-Pack"
source = root / (base + ".md")
intro, templates = source.read_text(encoding="utf-8-sig").split("# 50 proposal templates")
templates, emails = templates.split("# 10 client onboarding emails")
pages = []
for section in templates.strip().split("## ")[1:]:
    category, body = section.split("\n", 1)
    entries = re.findall(r"^(\d+)\. \*\*(.+?)\*\* — (.+)$", body, re.M)
    for start in range(0, len(entries), 5):
        pages.append((category, entries[start:start+5]))
letters = re.findall(r"## (\d+)\. (.+?)\n\s*Subject: (.+?)\n\s*([^#]+?)(?=\n## |\Z)", emails)
for start in range(0, len(letters), 3):
    pages.append(("Client emails", [(n, t, f"Subject: {s}\n{b.strip()}") for n,t,s,b in letters[start:start+3]]))
assert [int(n) for _, rows in pages for n, _, _ in rows] == list(range(1,51)) + list(range(1,11))

pdf = BytesIO()
c = Canvas(pdf, pagesize=(595,842))
c.setTitle("Freelance Proposal Starter Pack")
c.setAuthor("Cloud Vault")
doc = Document()
doc.core_properties.author = "Cloud Vault"
doc.core_properties.title = "Freelance Proposal Starter Pack"
doc.sections[0].header.paragraphs[0].text = "QuoteCraft   /   CLOUD VAULT"
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)
for name in ("Title","Heading 1","Heading 2"):
    doc.styles[name].font.color.rgb = RGBColor.from_string("35523B")

def page(label):
    c.setFillColor(HexColor("#F7F5EF"))
    c.rect(0,0,595,842,fill=1,stroke=0)
    c.setFillColor(HexColor("#D5FF4D"))
    c.rect(42,779,100,25,fill=1,stroke=0)
    c.setFillColor(HexColor("#17201D"))
    c.setFont("Helvetica-Bold",13)
    c.drawString(53,786,"QuoteCraft")
    c.setFont("Courier",10)
    c.drawRightString(553,786,label)
    c.drawString(42,31,"CLOUD VAULT")
    c.drawRightString(553,31,str(c.getPageNumber()).zfill(2))

def line(value,y,size=12,bold=False):
    style = ParagraphStyle("text",fontName="Helvetica-Bold" if bold else "Helvetica",
                           fontSize=size,leading=size*1.35,textColor=HexColor("#17201D"))
    p = Paragraph(escape(value).replace("\n","<br/>"),style)
    _, height = p.wrap(508,750)
    assert y-height > 50, "Content overflow"
    p.drawOn(c,43,y-height)
    return y-height-8

page("FREELANCER WORKBOOK")
doc.add_heading("Freelance Proposal Starter Pack",0)
y = line("Freelance Proposal",745,40,True)
y = line("Starter Pack",y+6,40,True)
guide = "Choose a project from the proposal library. Copy its scope into the outline below, replace the brackets, and use the proposal delivery email to send it to your client."
doc.add_paragraph(guide)
y = line(guide,y-12)
doc.add_heading("Quick proposal structure",1)
y = line("Quick proposal structure",y-20,20,True)
for label, body in re.findall(r"\*\*(.+?):\*\* (.+)",intro):
    p = doc.add_paragraph()
    p.add_run(label+": ").bold = True
    p.add_run(body)
    y = line(label+": "+body,y)
y = line("These templates are starting points, not contracts or legal advice.",y-8,10)
doc.add_paragraph("These templates are starting points, not contracts or legal advice.")
c.showPage()
for category, rows in pages:
    page(f"{rows[0][0]} - {rows[-1][0]}")
    doc.add_page_break()
    doc.add_heading(category,1)
    y = line(category,744,28,True)-14
    for number,title,body in rows:
        heading = f"{number}. {title}"
        doc.add_heading(heading,2)
        doc.add_paragraph(body)
        y = line(heading,y,15,True)
        y = line(body,y,11.5)-12
    c.showPage()
c.save()
word = BytesIO()
doc.save(word)
out = root / "private-delivery"
out.mkdir(exist_ok=True)
with ZipFile(out/(base+".zip"),"w",ZIP_DEFLATED) as bundle:
    bundle.write(source,source.name)
    bundle.writestr(base+".docx",word.getvalue())
    bundle.writestr(base+".pdf",pdf.getvalue())
    bundle.writestr("README.txt","QuoteCraft | Freelance Proposal Starter Pack\r\n\r\nExtract this ZIP first. All three editions contain the same templates.\r\nBrowse the PDF, edit the Word document, or copy plain text from the Markdown file.\r\n\r\n1. Open the quick proposal structure and copy it into a new document.\r\n2. Pick a project scope and replace every bracket with your client details.\r\n3. Review price, timing and deliverables before sending.\r\n4. Choose an email from the last section to deliver or follow up on your proposal.\r\n")
