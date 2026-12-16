import docx

doc = docx.Document("docs/original_Documento_Tecnico_Filatelia_Bolivia.docx")
print("Number of paragraphs:", len(doc.paragraphs))
for i in range(16):
    p = doc.paragraphs[i]
    print(f"P{i:02d} [{p.style.name}]: text={repr(p.text)}")
    print(f"     alignment={p.alignment}, space_before={p.paragraph_format.space_before}, space_after={p.paragraph_format.space_after}, line_spacing={p.paragraph_format.line_spacing}")
    for r in p.runs:
        print(f"     run: text={repr(r.text)}, font={r.font.name}, size={r.font.size}, bold={r.bold}, italic={r.italic}, color={r.font.color.rgb if r.font.color else None}")
        # check drawings
        for d in r._r.xpath('.//w:drawing'):
            print("        DRAWING XML:", d.tag)
