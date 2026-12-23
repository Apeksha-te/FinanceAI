"""Extract precise font info, margins, text positions from reference PDF."""
import pymupdf
import os, json

pdf_path = r"C:\Users\Admin\.gemini\antigravity\brain\a298bc97-20a7-432e-bd23-70bd95ebf22c\.user_uploaded\media_1795165599187_9375c7a5.pdf"
doc = pymupdf.open(pdf_path)

print(f"Pages: {len(doc)}")
print(f"Page size: {doc[0].rect.width:.1f} x {doc[0].rect.height:.1f} pts (A4)")

# Analyze fonts on pages 1, 4, 10, 15 (chapter starts, body text, tables)
for pg_idx in [0, 3, 9, 14, 19, 24]:
    if pg_idx >= len(doc):
        continue
    page = doc[pg_idx]
    print(f"\n=== PAGE {pg_idx+1} Font Analysis ===")
    blocks = page.get_text("dict")["blocks"]
    fonts_seen = {}
    for block in blocks:
        if "lines" not in block:
            continue
        for line in block["lines"]:
            for span in line["spans"]:
                key = (span["font"], round(span["size"], 1))
                txt = span["text"].strip()[:60]
                if key not in fonts_seen and txt:
                    fonts_seen[key] = txt
    for (font, size), sample in sorted(fonts_seen.items(), key=lambda x: -x[0][1]):
        print(f"  Font: {font:35s}  Size: {size:5.1f}pt  Sample: {sample}")

# Analyze margins by finding min x, max x, min y, max y of text across pages
all_x0, all_x1, all_y0, all_y1 = [], [], [], []
for pg_idx in range(min(len(doc), 38)):
    page = doc[pg_idx]
    blocks = page.get_text("dict")["blocks"]
    for block in blocks:
        if "lines" not in block:
            continue
        for line in block["lines"]:
            for span in line["spans"]:
                if span["text"].strip():
                    bbox = span["bbox"]
                    all_x0.append(bbox[0])
                    all_y0.append(bbox[1])
                    all_x1.append(bbox[2])
                    all_y1.append(bbox[3])

print(f"\n=== MARGIN ANALYSIS (all pages) ===")
print(f"Left margin (min x0): {min(all_x0):.1f}pts = {min(all_x0)/72:.2f}in")
print(f"Right margin (page_w - max x1): {doc[0].rect.width - max(all_x1):.1f}pts = {(doc[0].rect.width - max(all_x1))/72:.2f}in")
print(f"Top margin (min y0): {min(all_y0):.1f}pts = {min(all_y0)/72:.2f}in")
print(f"Bottom margin (page_h - max y1): {doc[0].rect.height - max(all_y1):.1f}pts = {(doc[0].rect.height - max(all_y1))/72:.2f}in")

# Render first few pages as images for visual reference
os.makedirs("Project_Report/ref_pages", exist_ok=True)
for pg_idx in [0, 3, 9, 14, 19, 24]:
    if pg_idx >= len(doc):
        continue
    page = doc[pg_idx]
    pix = page.get_pixmap(dpi=200)
    img_path = f"Project_Report/ref_pages/ref_page_{pg_idx+1}.png"
    pix.save(img_path)
    print(f"Saved reference page {pg_idx+1} as {img_path}")

# Extract header/footer text from page 1
page = doc[0]
blocks = page.get_text("dict")["blocks"]
print("\n=== PAGE 1 HEADER/FOOTER DETAILS ===")
for block in blocks:
    if "lines" not in block:
        continue
    for line in block["lines"]:
        y = line["bbox"][1]
        if y < 50 or y > 790:
            for span in line["spans"]:
                print(f"  y={y:.0f} font={span['font']} size={span['size']:.1f} text='{span['text']}'")

doc.close()
print("\nDone.")
