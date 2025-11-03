import fitz  # This now points to PyMuPDF

pdf_path = "./data/nvidia/Q126-NVDA_Company-Overview.pdf"
txt_path = "./data/nvidia/earnings.txt"

doc = fitz.open(pdf_path)
text = ""

for page in doc:
    text += page.get_text() + "\n\n"

with open(txt_path, "w", encoding="utf-8") as f:
    f.write(text)

print(f" PDF text saved to {txt_path}")
