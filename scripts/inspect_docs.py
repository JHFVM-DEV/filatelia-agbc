import os
import docx
import pypdf

docx_path = r"\\100.117.122.79\laptop\FILATELIA\Documento Tecnico Filatelia Bolivia.docx"
pdf_path = r"\\100.117.122.79\laptop\FILATELIA\DOCUMENTACION DE INTRANET 3.pdf"

print("========================================")
print("INSPECTING DOCX:", docx_path)
print("========================================")
doc = docx.Document(docx_path)
print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")
print(f"Total sections: {len(doc.sections)}")

for i, p in enumerate(doc.paragraphs):
    if i < 16 or 'Heading' in p.style.name or i > len(doc.paragraphs) - 10:
        print(f"P{i:02d} [{p.style.name}]: {repr(p.text)}")

print("\n--- TABLES IN DOCX ---")
for t_idx, table in enumerate(doc.tables):
    print(f"\nTable {t_idx+1}: {len(table.rows)} rows x {len(table.columns)} cols")
    for r_idx, row in enumerate(table.rows[:3]):
        row_cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
        print(f"  Row {r_idx}: {row_cells}")

print("\n========================================")
print("INSPECTING PDF:", pdf_path)
print("========================================")
reader = pypdf.PdfReader(pdf_path)
print(f"Total pages: {len(reader.pages)}")

# Print table of contents / outline
print("\n--- PDF OUTLINE ---")
def print_toc(outline, depth=0):
    for item in outline:
        if isinstance(item, list):
            print_toc(item, depth+1)
        else:
            title = getattr(item, 'title', str(item))
            page_num = ""
            try:
                page_num = reader.get_destination_page_number(item) + 1
            except Exception:
                pass
            print("  " * depth + f"- {title} (Page {page_num})")

try:
    print_toc(reader.outline)
except Exception as e:
    print(f"Outline error: {e}")

print("\n--- PDF INDEX PAGES (Pages 2-6) ---")
for p_idx in range(1, 6):
    print(f"\n*** Page {p_idx+1} ***")
    print(reader.pages[p_idx].extract_text()[:1500])
