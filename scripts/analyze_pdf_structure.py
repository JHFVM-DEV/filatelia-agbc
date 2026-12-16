import pypdf

reader = pypdf.PdfReader("docs/intranet3_ref.pdf")
print("Total pages:", len(reader.pages))

# Dump detailed outline
def walk_outline(outline, depth=0):
    for item in outline:
        if isinstance(item, list):
            walk_outline(item, depth+1)
        else:
            title = getattr(item, 'title', str(item))
            try:
                page = reader.get_destination_page_number(item) + 1
            except:
                page = "?"
            print("  "*depth + f"{title} (p.{page})")

print("--- FULL OUTLINE ---")
walk_outline(reader.outline)

# Print pages 2 to 6 which contain INDICE GENERAL, INDICE DE TABLAS, INDICE DE FIGURAS
for p in range(1, 6):
    print(f"\n==================== PAGE {p+1} ====================")
    print(reader.pages[p].extract_text())
