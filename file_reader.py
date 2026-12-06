import os
from docx import Document

def read_word_file(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError("الملف غير موجود")
    if not file_path.lower().endswith(".docx"):
        raise ValueError("من فضلك اختر ملف Word بصيغة DOCX")
    try:
        doc = Document(file_path)
        text = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text.strip())
        for table in doc.tables:
            for row in table.rows:
                row_text = [cell.text.strip() for cell in row.cells]
                text.append(" | ".join(row_text))
        extracted_text = "\\n".join(text)
        if not extracted_text.strip():
            return "الملف لا يحتوي على نص"
        return extracted_text
    except Exception as e:
        raise Exception(f"حدث خطأ أثناء قراءة الملف: {e}")

def read_manual_text(text):
    if not text.strip():
        raise ValueError("من فضلك أدخل نصاً")
    return text.strip()

def read_file(file_path):
    if file_path.lower().endswith(".docx"):
        return read_word_file(file_path)
    elif file_path.lower().endswith(".pdf"):
        from pdf_reader import read_pdf_file
        return read_pdf_file(file_path)
    elif file_path.lower().endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    else:
        raise ValueError("نوع الملف غير مدعوم")

if __name__ == "__main__":
    print("Smart Study Assistant - Word Reader")
    choice = input("1- قراءة ملف Word\\n2- إدخال نص يدوي\\nاختار: ")
    if choice == "1":
        file_path = input("أدخل مسار ملف Word: ")
        try:
            result = read_word_file(file_path)
            print("\\nالنص المستخرج:\\n")
            print(result)
        except Exception as e:
            print("خطأ:", e)
    elif choice == "2":
        manual_text = input("اكتبي النص: ")
        print("\\nالنص المستخرج:\\n")
        print(read_manual_text(manual_text))
    else:
        print("اختيار غير صحيح")
