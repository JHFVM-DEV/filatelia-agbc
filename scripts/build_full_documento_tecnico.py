import os
import sys
import shutil
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from doc_common import (
    ROOT, COLOR_MUTED, COLOR_PRIMARY
)
ORIGINAL_DOCX = os.path.join(ROOT, 'docs', 'original_Documento_Tecnico_Filatelia_Bolivia.docx')
from doc_content_indices import render_indices
from doc_content_cap1 import render_capitulo_1
from doc_content_cap2 import render_capitulo_2
from doc_content_cap3 import render_capitulo_3
from doc_content_cap4 import render_capitulo_4
from doc_content_cap5 import render_capitulo_5

OUTPUT_LOCAL = os.path.join(ROOT, 'docs', 'Documento_Tecnico_Filatelia_Bolivia_Completo.docx')
TARGET_UNC = r"\\100.117.122.79\laptop\FILATELIA\Documento Tecnico Filatelia Bolivia.docx"

def add_page_number_field(run):
    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve'); instrText.text = "PAGE"
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar'); fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def main():
    print(f"Loading original docx: {ORIGINAL_DOCX}")
    doc = Document(ORIGINAL_DOCX)
    
    print(f"Original paragraphs count: {len(doc.paragraphs)}")
    print(f"Original tables count: {len(doc.tables)}")

    # 1. Preserve Cover Page (Paragraphs 0 to 12)
    # Update P01 title to 'DOCUMENTO TÉCNICO' while preserving all font styling
    p1 = doc.paragraphs[1]
    if len(p1.runs) > 0 and 'MANUAL DE USUARIO' in p1.runs[0].text:
        print("Updating cover title run from 'MANUAL DE USUARIO' to 'DOCUMENTO TÉCNICO'")
        p1.runs[0].text = 'DOCUMENTO TÉCNICO'

    # Remove all old tables
    for t in list(doc.tables):
        p_elm = t._tbl.getparent()
        p_elm.remove(t._tbl)

    # Remove all paragraphs after paragraph 12
    p_elements = list(doc.paragraphs)
    for p in p_elements[13:]:
        p_elm = p._p.getparent()
        if p_elm is not None:
            p_elm.remove(p._p)

    print(f"Cover preserved. Current paragraphs: {len(doc.paragraphs)}")

    # Add a page break after the cover page
    doc.add_page_break()

    # Configure Margins, Headers and Footers for Section
    sec = doc.sections[0]
    sec.top_margin = Inches(0.85)
    sec.bottom_margin = Inches(0.85)
    sec.left_margin = Inches(0.85)
    sec.right_margin = Inches(0.85)
    sec.different_first_page_header_footer = True

    # First page header/footer empty (cover page)
    first_header = sec.first_page_header
    first_header.is_linked_to_previous = False
    if len(first_header.paragraphs) > 0:
        first_header.paragraphs[0].text = ""

    first_footer = sec.first_page_footer
    first_footer.is_linked_to_previous = False
    if len(first_footer.paragraphs) > 0:
        first_footer.paragraphs[0].text = ""

    # Normal Header (Page 2 onwards)
    header = sec.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.text = ""
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("AGENCIA BOLIVIANA DE CORREOS (AGBC)  |  DOCUMENTO TÉCNICO — FILATELIA BOLIVIA")
    hrun.font.name = "Calibri"
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = COLOR_MUTED

    # Normal Footer (Page 2 onwards)
    footer = sec.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0]
    fp.text = ""
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    frun1 = fp.add_run("Plataforma Filatelia Bolivia (Filatelia2)  |  Área de Sistemas e Infraestructura Tecnológica     —     Página ")
    frun1.font.name = "Calibri"
    frun1.font.size = Pt(8)
    frun1.font.color.rgb = COLOR_MUTED
    add_page_number_field(fp.add_run())

    # Build chapters
    print("Building Índices...")
    render_indices(doc)

    print("Building Capítulo 1: Descripción General del Sistema...")
    render_capitulo_1(doc)
    doc.add_page_break()

    print("Building Capítulo 2: Análisis de Requisitos...")
    render_capitulo_2(doc)
    doc.add_page_break()

    print("Building Capítulo 3: Diseño del Sistema...")
    render_capitulo_3(doc)
    doc.add_page_break()

    print("Building Capítulo 4: Desarrollo e Implementación...")
    render_capitulo_4(doc)
    doc.add_page_break()

    print("Building Capítulo 5: Pruebas y Calidad...")
    render_capitulo_5(doc)

    # Save locally
    print(f"Saving to local path: {OUTPUT_LOCAL}")
    doc.save(OUTPUT_LOCAL)
    local_size = os.path.getsize(OUTPUT_LOCAL)
    print(f"Local document saved successfully! File size: {local_size:,} bytes")

    # Verify target UNC path availability
    print(f"Copying to target UNC path: {TARGET_UNC}")
    shutil.copyfile(OUTPUT_LOCAL, TARGET_UNC)
    unc_size = os.path.getsize(TARGET_UNC)
    print(f"Target UNC document updated successfully! File size: {unc_size:,} bytes")
    print("ALL TASKS COMPLETED PERFECTLY!")

if __name__ == '__main__':
    main()
