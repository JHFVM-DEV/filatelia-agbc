import docx

doc_path = "docs/Documento_Tecnico_Filatelia_Bolivia_Completo.docx"
doc = docx.Document(doc_path)

print("=== STATS OF GENERATED DOCUMENT ===")
print(f"Total Paragraphs: {len(doc.paragraphs)}")
print(f"Total Tables: {len(doc.tables)}")
print(f"Total Sections: {len(doc.sections)}")

headings = [p.text for p in doc.paragraphs if p.text.startswith("CAPÍTULO") or p.text.startswith("1.") or p.text.startswith("2.") or p.text.startswith("3.") or p.text.startswith("4.") or p.text.startswith("5.") or p.text in ["ÍNDICE GENERAL", "ÍNDICE DE TABLAS", "ÍNDICE DE FIGURAS", "CONCLUSIONES", "RECOMENDACIONES", "BIBLIOGRAFÍA"]]

print(f"\nTotal Headings Found: {len(headings)}")
for h in headings[:25]:
    print(f"  - {h}")

print("\n--- SAMPLE COVER PAGE (Paragraphs 0-12) ---")
for i in range(13):
    p = doc.paragraphs[i]
    if p.text.strip():
        print(f"P{i:02d}: {repr(p.text)}")
    drawings = p._p.xpath('.//w:drawing')
    if drawings:
        print(f"P{i:02d} has {len(drawings)} drawing/image elements.")

print("\n--- SAMPLE TABLES ---")
print(f"Table 1 rows: {len(doc.tables[0].rows)} x cols: {len(doc.tables[0].columns)}")
for r in doc.tables[0].rows[:3]:
    print("  ", [c.text.strip().replace('\n', ' ') for c in r.cells])

print(f"\nTable 5 (RF) rows: {len(doc.tables[4].rows)} x cols: {len(doc.tables[4].columns)}")
print(f"Table 26 (CP) rows: {len(doc.tables[25].rows)} x cols: {len(doc.tables[25].columns)}")
