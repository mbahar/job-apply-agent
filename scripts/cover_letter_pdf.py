"""Turn a cover-note text file into a one-page PDF for file-only cover-letter fields.
Usage: python3 cover_letter_pdf.py note.txt "Name · City, ST · phone · email · linkedin" out.pdf   (pip install reportlab)"""
import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
src, header, out = sys.argv[1:4]
st = getSampleStyleSheet()['Normal']; st.fontSize = 11; st.leading = 15
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
parts = [Paragraph(esc(header), st), Spacer(1, 18)]
for p in open(src, encoding='utf-8').read().strip().split('\n\n'): parts += [Paragraph(esc(p), st), Spacer(1, 10)]
SimpleDocTemplate(out, pagesize=letter, leftMargin=72, rightMargin=72, topMargin=72).build(parts)
print('wrote', out)
