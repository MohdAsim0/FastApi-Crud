import docx2txt

# Extract all text from a DOCX file
text = docx2txt.process("Untitled document.docx")

print("Extracted text:")
print(text)
