import pypdf

reader = pypdf.PdfReader("docs/intranet3_ref.pdf")
print("Total pages:", len(reader.pages))

image_count = 0
for idx, page in enumerate(reader.pages):
    imgs = page.images
    if imgs:
        print(f"Page {idx+1} has {len(imgs)} image(s): {[img.name for img in imgs]}")
        image_count += len(imgs)
print(f"Total images found: {image_count}")
