import pymupdf
import os

pdf_path = r'C:\Users\Admin\Downloads\Autonomous_Tax_Finance_Report_Reformatted (1).pdf'
doc = pymupdf.open(pdf_path)
print(f"Total Pages: {len(doc)}")
print("Page 1 Size:", doc[0].rect)

print("\n" + "="*50)
print("EXTRACTING METADATA & CONTENT SAMPLE FROM EACH PAGE")
print("="*50)

full_text = []
for i in range(len(doc)):
    page_text = doc[i].get_text('text')
    full_text.append(f"--- PAGE {i+1} ---\n" + page_text)
    lines = [l.strip() for l in page_text.split('\n') if l.strip()]
    print(f"\n--- Page {i+1} (Lines: {len(lines)}) ---")
    for l in lines[:6]:
        print("  ", l)
    # Check for specific keywords
    keywords = [l for l in lines if any(k in l.lower() for k in [
        'chapter', 'figure', 'fig', 'table', 'next.js', 'react', 'mysql', 'python', 'sqlite', 'mongodb', 
        'gemini', 'openai', 'regime', '87a', 'deduction', 'loan', 'malnad', 'visvesvaraya'
    ])]
    if keywords:
        print("   Key terms found:", keywords[:4])

doc.close()

# Save complete text dump for detailed examination
with open('Project_Report/downloaded_pdf_text.txt', 'w', encoding='utf-8') as f:
    f.write('\n\n'.join(full_text))

print("\nFull text saved to Project_Report/downloaded_pdf_text.txt")
