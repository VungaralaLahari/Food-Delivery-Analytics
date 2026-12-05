from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

PURPLE = RGBColor(0x3B,0x24,0x38)
CORAL = RGBColor(0xD9,0x6C,0x5F)
MAUVE = RGBColor(0xA7,0x8B,0x9A)
AMBER = RGBColor(0xE6,0xA2,0x3C)
GREY = RGBColor(0x59,0x59,0x59)
LIGHT = "F7F3F0"
HEADER_FILL = "3B2438"
ALT_FILL = "F2ECE8"
CODE_FILL = "F4F4F4"
CALLOUT_FILL = "FFF4E5"

def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill)
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=90, right=90):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for k,v in [('top',top),('bottom',bottom),('start',left),('end',right)]:
        el = OxmlElement(f'w:{k}')
        el.set(qn('w:w'), str(v))
        el.set(qn('w:type'), 'dxa')
        tcMar.append(el)
    tcPr.append(tcMar)

def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader')
    tblHeader.set(qn('w:val'), 'true')
    trPr.append(tblHeader)

def set_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    cantSplit = OxmlElement('w:cantSplit')
    cantSplit.set(qn('w:val'), 'true')
    trPr.append(cantSplit)

def set_col_widths(table, widths):
    for row in table.rows:
        for i,w in enumerate(widths):
            if i < len(row.cells):
                row.cells[i].width = Inches(w)

def add_table(doc, headers, rows, widths=None, font_size=8.5, header_fill=HEADER_FILL,
              zebra=True, align_center=False, first_col_bold=False):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    hdr = table.rows[0]
    set_repeat_header(hdr); set_cant_split(hdr)
    for i,h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(str(h)); r.bold = True; r.font.size = Pt(font_size); r.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
        set_cell_shading(cell, header_fill); set_cell_margins(cell)
    for ri,row in enumerate(rows):
        cells = table.add_row().cells
        set_cant_split(table.rows[-1])
        for i,val in enumerate(row):
            cell = cells[i]
            cell.text = ''
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if align_center else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(str(val)); r.font.size = Pt(font_size)
            if first_col_bold and i == 0: r.bold = True
            set_cell_margins(cell)
            if zebra and ri % 2 == 1:
                set_cell_shading(cell, ALT_FILL)
    if widths:
        set_col_widths(table, widths)
    doc.add_paragraph()
    return table

def add_code(doc, code, caption=None, font_size=8.0):
    if caption:
        p = doc.add_paragraph()
        r = p.add_run(caption); r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GREY
    table = doc.add_table(rows=1, cols=1)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, CODE_FILL); set_cell_margins(cell, 90, 90, 120, 120)
    cell.width = Inches(6.7)
    # clear default paragraph
    cell.text = ''
    first = True
    for line in str(code).split('\n'):
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(line if line else ' ')
        r.font.name = 'Consolas'; r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Consolas')
        r.font.size = Pt(font_size)
    doc.add_paragraph()
    return table

def add_callout(doc, title, body, fill=CALLOUT_FILL):
    table = doc.add_table(rows=1, cols=1)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, fill); set_cell_margins(cell, 110, 110, 140, 140)
    cell.text = ''
    p = cell.paragraphs[0]
    r = p.add_run(title); r.bold = True; r.font.size = Pt(9.5); r.font.color.rgb = PURPLE
    p2 = cell.add_paragraph()
    r2 = p2.add_run(body); r2.font.size = Pt(9.5)
    p2.paragraph_format.space_after = Pt(0)
    doc.add_paragraph()

def add_bullets(doc, items, style='List Bullet'):
    for it in items:
        p = doc.add_paragraph(style=style)
        add_inline(p, it)

def add_inline(p, text):
    # supports **bold** and `code`
    import re
    tokens = re.split(r'(\*\*.*?\*\*|`.*?`)', text)
    for tok in tokens:
        if not tok: continue
        if tok.startswith('**') and tok.endswith('**') and len(tok) > 4:
            r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith('`') and tok.endswith('`') and len(tok) > 2:
            r = p.add_run(tok[1:-1]); r.font.name = 'Consolas'; r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Consolas'); r.font.size = Pt(9.5)
        else:
            p.add_run(tok)
    return p

def add_para(doc, text, style=None, bold=False, italic=False, size=None, color=None, align=None, space_after=6):
    p = doc.add_paragraph(style=style)
    add_inline(p, text)
    if bold or italic or size or color:
        for r in p.runs:
            if bold: r.bold = True
            if italic: r.italic = True
            if size: r.font.size = Pt(size)
            if color: r.font.color.rgb = color
    if align is not None: p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p

def add_image(doc, path, width=6.4, caption=None):
    if os.path.exists(path):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(path, width=Inches(width))
        if caption:
            cp = doc.add_paragraph(); cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = cp.add_run(caption); r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GREY
    else:
        add_para(doc, f"[Image not found: {path}]", italic=True, color=GREY)

def add_page_break(doc):
    doc.add_page_break()

def add_toc(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    fldChar = OxmlElement('w:fldChar'); fldChar.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'TOC \\o "1-2" \\h \\z \\u'
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t'); t.text = 'Right-click and choose Update Field to build the contents.'
    fldChar3 = OxmlElement('w:fldChar'); fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar); run._r.append(instrText); run._r.append(fldChar2); run._r.append(t); run._r.append(fldChar3)

def add_field(paragraph, instr):
    run = paragraph.add_run()
    fldChar = OxmlElement('w:fldChar'); fldChar.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve'); instrText.text = instr
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t'); t.text = '1'
    fldChar3 = OxmlElement('w:fldChar'); fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar); run._r.append(instrText); run._r.append(fldChar2); run._r.append(t); run._r.append(fldChar3)

def setup_document(title, subtitle, header_text):
    doc = Document()
    # page setup A4
    for section in doc.sections:
        section.page_width = Cm(21.0); section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0); section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.0); section.right_margin = Cm(2.0)
        section.different_first_page_header_footer = True
        # header
        hp = section.header.paragraphs[0]
        hp.text = ''
        r = hp.add_run(header_text); r.font.size = Pt(8); r.font.color.rgb = GREY
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        # footer
        fp = section.footer.paragraphs[0]
        fp.text = ''
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run('Page '); r.font.size = Pt(8); r.font.color.rgb = GREY
        add_field(fp, 'PAGE')
        r = fp.add_run(' of '); r.font.size = Pt(8); r.font.color.rgb = GREY
        add_field(fp, 'NUMPAGES')
    # styles
    st = doc.styles['Normal']
    st.font.name = 'Calibri'; st.font.size = Pt(10.5)
    st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.12
    for name,size,color,before,after in [('Heading 1',18,PURPLE,18,8),('Heading 2',13.5,CORAL,14,6),('Heading 3',11.5,PURPLE,10,4)]:
        s = doc.styles[name]
        s.font.name = 'Calibri'; s.font.size = Pt(size); s.font.bold = True; s.font.color.rgb = color
        s.paragraph_format.space_before = Pt(before); s.paragraph_format.space_after = Pt(after)
        s.paragraph_format.keep_with_next = True
    doc.styles['Heading 1'].paragraph_format.page_break_before = True
    # core props
    doc.core_properties.title = title
    doc.core_properties.subject = subtitle
    doc.core_properties.author = 'Data Analyst Portfolio Project'
    doc.core_properties.comments = 'Generated from the Food Delivery Analytics project files.'
    return doc

def cover(doc, title, subtitle, tagline, meta_lines):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(80)
    r = p.add_run(title); r.bold = True; r.font.size = Pt(30); r.font.color.rgb = PURPLE
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run(subtitle); r2.font.size = Pt(16); r2.font.color.rgb = CORAL; r2.bold = True
    p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = p3.add_run(tagline); r3.italic = True; r3.font.size = Pt(11); r3.font.color.rgb = GREY
    doc.add_paragraph(); doc.add_paragraph()
    # rule
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.rows[0].cells[0]; set_cell_shading(c, 'D96C5F'); c.text = ''
    for line in meta_lines:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(line); r.font.size = Pt(10); r.font.color.rgb = GREY
    doc.add_page_break()
