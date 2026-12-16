import docx

docx_path = r"\\100.117.122.79\laptop\FILATELIA\Documento Tecnico Filatelia Bolivia.docx"
doc = docx.Document(docx_path)

print("=== PARAGRAPHS 0 TO 15 ===")
for i in range(min(16, len(doc.paragraphs))):
    p = doc.paragraphs[i]
    print(f"P{i:02d} | style={p.style.name} | alignment={p.alignment} | text={repr(p.text)}")
    for r in p.runs:
        print(f"   run: text={repr(r.text)}, font={r.font.name}, size={r.font.size}, bold={r.bold}, italic={r.italic}, color={r.font.color.rgb if r.font.color else None}")
        # Check if run has drawing/blip/images
        drawings = r._r.xpath('.//w:drawing')
        if drawings:
            print(f"      [DRAWING/IMAGE FOUND: {len(drawings)}]")
