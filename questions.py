from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_review_questions(lecture_text: str) -> str:
    if not lecture_text or lecture_text.strip() == "":
        return "عذراً، نص المحاضرة فارغ"

    prompt = f"""
اقرأ نص المحاضرة التالي بعناية، ثم قم بتوليد أسئلة مراجعة شاملة ومفيدة للطلاب تتضمن:
1. أسئلة اختيار من متعدد (MCQs) مع تحديد الإجابة الصحيحة
2. أسئلة مقالية قصيرة تختبر الفهم والتحليل

نص المحاضرة:
{lecture_text}

اجعل التنسيق منظم وواضح تماماً.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"حدث خطأ أثناء توليد الأسئلة: {e}"
