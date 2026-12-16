import pypdf

reader = pypdf.PdfReader("docs/intranet3_ref.pdf")

# Let's inspect page by page summaries or headings
for i, page in enumerate(reader.pages):
    text = page.extract_text()
    first_lines = [l.strip() for l in text.splitlines() if l.strip()][:3]
    header = " | ".join(first_lines)
    print(f"Page {i+1}: {header[:100]}")
