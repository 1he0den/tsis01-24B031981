"""Build clearly marked draft report, AI evidence and slide deck from working sources.

Requires reportlab and python-pptx. This script never turns pending facts into claims.
After real launch, update Markdown/CSV and AI transcripts, then rerun it.
"""
from __future__ import annotations

import csv
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.tooling'))  # optional local install

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

OUT = ROOT / 'submission'
OUT.mkdir(exist_ok=True)
arial = Path('C:/Windows/Fonts/arial.ttf')
arial_bold = Path('C:/Windows/Fonts/arialbd.ttf')
if arial.exists():
    pdfmetrics.registerFont(TTFont('ArialLocal', str(arial)))
    pdfmetrics.registerFont(TTFont('ArialLocal-Bold', str(arial_bold)))
    font, bold = 'ArialLocal', 'ArialLocal-Bold'
else:
    font = bold = 'Helvetica'

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverX', fontName=bold, fontSize=23, leading=28, textColor=colors.HexColor('#243928'), spaceAfter=14))
styles.add(ParagraphStyle(name='H1X', fontName=bold, fontSize=15, leading=19, textColor=colors.HexColor('#243928'), spaceBefore=13, spaceAfter=8))
styles.add(ParagraphStyle(name='H2X', fontName=bold, fontSize=11, leading=15, textColor=colors.HexColor('#44613e'), spaceBefore=10, spaceAfter=5))
styles.add(ParagraphStyle(name='BodyX', fontName=font, fontSize=9, leading=13, spaceAfter=5))
styles.add(ParagraphStyle(name='SmallX', fontName=font, fontSize=7.5, leading=10.5, spaceAfter=4))
styles.add(ParagraphStyle(name='NoteX', fontName=bold, fontSize=10, leading=14, textColor=colors.HexColor('#9a5134'), spaceAfter=9))

def clean(line: str) -> str:
    return html.escape(line.replace('`', '').replace('**', '').replace('->', '→'))

def markdown_flow(path: Path):
    story = []
    for raw in path.read_text(encoding='utf-8').splitlines():
        line = raw.strip()
        if not line or line.startswith('```') or line.startswith('| ---') or line.startswith('|---'):
            continue
        if line.startswith('# '):
            story.append(Paragraph(clean(line[2:]), styles['H1X']))
        elif line.startswith('## '):
            story.append(Paragraph(clean(line[3:]), styles['H2X']))
        elif line.startswith('|'):
            story.append(Paragraph(clean(' · '.join(x.strip() for x in line.strip('|').split('|'))), styles['SmallX']))
        elif line.startswith(('-', '*')) and len(line) > 1 and line[1] == ' ':
            story.append(Paragraph('• ' + clean(line[2:]), styles['BodyX']))
        else:
            story.append(Paragraph(clean(line), styles['BodyX']))
    return story

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont(font, 8)
    canvas.setFillColor(colors.HexColor('#667769'))
    canvas.drawString(18 * mm, 13 * mm, 'TSIS #01 · Rustem Sabyrov · DRAFT until final release evidence is added')
    canvas.drawRightString(195 * mm, 13 * mm, str(doc.page))
    canvas.restoreState()

def pdf(name: str, story):
    SimpleDocTemplate(str(OUT / name), pagesize=A4, leftMargin=18*mm,
                      rightMargin=18*mm, topMargin=19*mm, bottomMargin=20*mm,
                      title=name).build(story, onFirstPage=footer, onLaterPages=footer)

report = [Paragraph('TSIS #01 — Personal Website', styles['CoverX']),
          Paragraph('Rustem Sabyrov · 24B031981 · Thu, 14 - 17', styles['H2X']),
          Paragraph('DRAFT: public launch, hosted tests, another-person testing and six AI transcripts are recorded; teacher checkpoints and final SHA are pending.', styles['NoteX'])]
for n in range(1, 9):
    report.append(PageBreak())
    path = next((ROOT / 'docs').glob(f'{n:02}_*.md'))
    report.extend(markdown_flow(path))
for filename in ('requirements.csv', 'tests.csv'):
    report.append(PageBreak())
    report.append(Paragraph(filename, styles['H1X']))
    with (ROOT / 'docs' / filename).open(encoding='utf-8', newline='') as f:
        for row in csv.reader(f):
            report.append(Paragraph(clean(' | '.join(row)), styles['SmallX']))
pdf('01_Report.pdf', report)

ai = [Paragraph('TSIS #01 — AI Evidence', styles['CoverX']),
      Paragraph('Six exact prompts and complete user-facing assistant responses recovered from the local Codex session log; each exchange includes evaluation and verification.', styles['NoteX'])]
for path in sorted((ROOT / 'ai').glob('exchange-*.md')):
    ai.append(PageBreak())
    ai.extend(markdown_flow(path))
pdf('03_AI_Evidence.pdf', ai)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
bg = RGBColor(246, 249, 241)
ink = RGBColor(37, 56, 40)
accent = RGBColor(91, 125, 53)

def add_slide(title: str, bullets: list[str], label: str = 'DRAFT · 2026-12-05'):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = bg
    shape = slide.shapes.add_textbox(Inches(.75), Inches(.55), Inches(11.8), Inches(.85))
    p = shape.text_frame.paragraphs[0]
    p.text = title
    p.font.name = 'Arial'
    p.font.size = Pt(31)
    p.font.bold = True
    p.font.color.rgb = ink
    box = slide.shapes.add_textbox(Inches(.85), Inches(1.7), Inches(11.5), Inches(4.9))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = '•  ' + item
        p.font.name = 'Arial'
        p.font.size = Pt(23)
        p.font.color.rgb = ink
        p.space_after = Pt(17)
    foot = slide.shapes.add_textbox(Inches(.85), Inches(7.02), Inches(11.5), Inches(.25))
    p = foot.text_frame.paragraphs[0]
    p.text = f'Rustem Sabyrov · TSIS #01                                               {label}'
    p.font.name = 'Arial'
    p.font.size = Pt(10)
    p.font.color.rgb = accent

add_slide('Personal portfolio · TSIS #01', ['Rustem Sabyrov · KBTU Information Systems', 'One page · Kazakh, Russian and English', 'Live on InfinityFree: https://r-sabyrov.gt.tc/'])
add_slide('Development path', ['Assignment and template reviewed; content selected with privacy boundaries', 'Iteration 1: content, education, projects and responsive layout', 'Iteration 2: translations, visual components, scroll behavior and checks'])
add_slide('Website features', ['Eight assessed content blocks plus work experience', 'Language buttons update content, title, description and html lang', 'Fixed cube background, translucent cards and anchor navigation', 'Reduced-motion support and mobile dock'])
add_slide('Architecture and decisions', ['React + TypeScript + Vite build to static src/ for InfinityFree', 'Translation dictionary separated from page layout', 'No backend, forms, authentication, cookies or analytics', 'WebGL background has a fallback and lower idle work'])
add_slide('Challenges and corrections', ['First scroll reveal did not visibly work on navigation; observer and Web Animations API replaced it', 'Cube field was reduced and GPU work limited', 'Private details and unsupported claims were excluded', 'Unused direct framer-motion dependency was removed'])
add_slide('Quality evidence', ['19 of 19 local and 19 of 19 hosted Edge checks passed', 'Another person reported language, menu and project checks successful', 'All eight acceptance criteria map to tests', 'Teacher supervision has not occurred'])
add_slide('Launch and submission', ['Public GitHub repository and InfinityFree HTTPS site are live', 'Six exact AI exchanges and first usable response are preserved', 'Record any real teacher feedback; do not invent checkpoints', 'Then tag v1.0, record full SHA and submit the form'])
prs.save(str(OUT / '05_presentation.pptx'))
print('Created draft PDF report, AI evidence and PowerPoint presentation.')
