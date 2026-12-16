import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

# Paths
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ORIGINAL_DOCX = os.path.join(ROOT, 'docs', 'original_Documento_Tecnico_Filatelia_Bolivia.docx')
OUTPUT_LOCAL = os.path.join(ROOT, 'docs', 'Documento_Tecnico_Filatelia_Bolivia_Completo.docx')
OUTPUT_UNC = r"\\100.117.122.79\laptop\FILATELIA\Documento Tecnico Filatelia Bolivia.docx"

DIAGRAMS_DIR = os.path.join(ROOT, 'docs', 'diagrams')
SCREENSHOTS_DIR = os.path.join(ROOT, 'docs', 'screenshots')

# Color constants
COLOR_PRIMARY = RGBColor(11, 59, 96)       # #0B3B60 Navy
COLOR_SECONDARY = RGBColor(32, 83, 154)    # #20539A Blue
COLOR_ACCENT = RGBColor(217, 155, 0)      # #D99B00 Gold
COLOR_TEXT = RGBColor(30, 41, 59)          # #1E293B Slate 800
COLOR_MUTED = RGBColor(100, 116, 139)      # #64748B Slate 500

HEX_PRIMARY = "0B3B60"
HEX_SECONDARY = "20539A"
HEX_LIGHT_BG = "F0F4F8"
HEX_ZEBRA = "F8FAFC"
HEX_BORDER = "CBD5E1"
HEX_CODE_BG = "F1F5F9"
HEX_CALLOUT_BG = "F0F9FF"

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color=HEX_BORDER, sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def add_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:cantSplit'))

def add_tbl_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:tblHeader'))

def add_page_number_field(run):
    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve'); instrText.text = "PAGE"
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar'); fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

print("Helper definitions OK.")
