"""
شرح مختصر:
يقوم هذا الجزء بقراءة ملفات Word واستخراج النصوص الموجودة بداخلها، بما في ذلك النصوص الموجودة في الجداول.
كما يسمح للطالب بإدخال النص يدويًا، وتجهيزه ليتم إرساله إلى الذكاء الاصطناعي لتلخيصه أو إنشاء أسئلة عليه أو شرح الكلمات الصعبة.
"""

from docx import Document
import os


def read_word_file(file_path):
    """
    قراءة ملف Word واستخراج النص الموجود بداخله.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError("الملف غير موجود!")

    if not file_path.lower().endswith(".docx"):
        raise ValueError("من فضلك اختاري ملف Word بصيغة DOCX")

    try:
        doc = Document(file_path)
        text = []

        # استخراج النص من الفقرات
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text)

        # استخراج النص من الجداول
        for table in doc.tables:
            for row in table.rows:
                row_text = [cell.text for cell in row.cells]
                text.append(" | ".join(row_text))

        extracted_text = "\n".join(text)

        if not extracted_text.strip():
            return "الملف لا يحتوي على نص."

        return extracted_text

    except Exception as e:
        raise Exception(f"حدث خطأ أثناء قراءة الملف: {e}")


def read_manual_text(text):
    """
    استقبال النص الذي يكتبه الطالب بنفسه.
    """
    if not text.strip():
        return "من فضلك أدخل النص أولاً."

    return text.strip()


if __name__ == "__main__":
    print("Smart Study Assistant - Word Reader")
    choice = input("1- قراءة ملف Word\n2- إدخال نص يدوي\nاختاري: ")

    if choice == "1":
        file_path = input("أدخلي مسار ملف Word: ")
        try:
            result = read_word_file(file_path)
            print("\nالنص المستخرج:\n")
            print(result)
        except Exception as e:
            print("خطأ:", e)

    elif choice == "2":
        manual_text = input("اكتبي النص: ")
        print("\nالنص المدخل:\n")
        print(read_manual_text(manual_text))

    else:
        print("اختيار غير صحيح.")
