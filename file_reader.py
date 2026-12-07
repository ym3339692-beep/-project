import os
from docx import Document

def read_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".docx":
        doc = Document(file_path)
        text = "\n".join([p.text for p in doc.paragraphs])
        return text
    elif ext == ".txt":
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    elif ext == ".pdf":
        from pdf_reader import read_pdf
        return read_pdf(file_path)
    else:
        raise ValueError("نوع الملف غير مدعوم")
