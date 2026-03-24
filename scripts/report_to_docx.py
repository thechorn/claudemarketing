#!/usr/bin/env python3
"""Convert Klaviyo executive report markdown to .docx"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

def add_table_from_md(doc, lines):
    rows = [l.strip() for l in lines if l.strip() and not re.match(r'^\|[-| ]+\|$', l.strip())]
    if not rows:
        return
    data = [[cell.strip() for cell in row.strip('|').split('|')] for row in rows]
    # Normalize all rows to the same column count
    max_cols = max(len(r) for r in data)
    data = [r + [''] * (max_cols - len(r)) for r in data]
    table = doc.add_table(rows=len(data), cols=max_cols)
    table.style = 'Light List Accent 1'
    for i, row in enumerate(data):
        for j, cell in enumerate(row):
            cell_text = re.sub(r'\*\*|__', '', cell).replace('✅', '✓').replace('⚠️', '!').replace('🔴', '!!').replace('🚨', '[!]').replace('⭐', '*')
            p = table.cell(i, j).paragraphs[0]
            run = p.add_run(cell_text)
            if i == 0:
                run.bold = True
    doc.add_paragraph()

def strip_inline(text):
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'__(.+?)__', r'\1', text)
    text = re.sub(r'`(.+?)`', r'\1', text)
    return text

def build_docx(md_path, out_path):
    doc = Document()

    # Margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.2)
        section.right_margin = Inches(1.2)

    with open(md_path, 'r') as f:
        lines = f.readlines()

    i = 0
    table_lines = []
    in_table = False

    while i < len(lines):
        line = lines[i].rstrip('\n')

        # Detect table
        if line.strip().startswith('|'):
            table_lines.append(line)
            in_table = True
            i += 1
            continue
        else:
            if in_table:
                add_table_from_md(doc, table_lines)
                table_lines = []
                in_table = False

        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Headings
        if stripped.startswith('#### '):
            p = doc.add_heading(strip_inline(stripped[5:]), level=4)
        elif stripped.startswith('### '):
            p = doc.add_heading(strip_inline(stripped[4:]), level=3)
        elif stripped.startswith('## '):
            p = doc.add_heading(strip_inline(stripped[3:]), level=2)
        elif stripped.startswith('# '):
            p = doc.add_heading(strip_inline(stripped[2:]), level=1)
        elif stripped == '---':
            doc.add_paragraph('─' * 60)
        elif stripped.startswith('- ') or stripped.startswith('* '):
            p = doc.add_paragraph(style='List Bullet')
            text = strip_inline(stripped[2:]).replace('🔴', '[HIGH]').replace('🟡', '[MED]').replace('✅', '[OK]').replace('⚠️', '[WARN]').replace('🚨', '[ALERT]')
            p.add_run(text)
        elif re.match(r'^\d+\.', stripped):
            p = doc.add_paragraph(style='List Number')
            text = strip_inline(re.sub(r'^\d+\.\s*', '', stripped)).replace('🔴', '[HIGH]').replace('🟡', '[MED]').replace('✅', '[OK]').replace('⚠️', '[WARN]').replace('🚨', '[ALERT]')
            p.add_run(text)
        elif stripped.startswith('*') and stripped.endswith('*') and not stripped.startswith('**'):
            p = doc.add_paragraph()
            run = p.add_run(strip_inline(stripped[1:-1]))
            run.italic = True
        else:
            # Regular paragraph — handle **bold** inline
            p = doc.add_paragraph()
            parts = re.split(r'(\*\*[^*]+\*\*)', line.strip())
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                else:
                    clean = part.replace('✅', '[OK]').replace('⚠️', '[WARN]').replace('🔴', '[HIGH]').replace('🚨', '[ALERT]').replace('⭐', '*')
                    p.add_run(clean)

        i += 1

    if in_table and table_lines:
        add_table_from_md(doc, table_lines)

    doc.save(out_path)
    print(f"Saved: {out_path}")

if __name__ == '__main__':
    build_docx(
        '/home/user/claudemarketing/reports/klaviyo-executive-report-2026-03-24.md',
        '/home/user/claudemarketing/reports/klaviyo-executive-report-2026-03-24.docx'
    )
