import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_review_questions(lecture_text: str) -> str:
    if not lecture_text or lecture_text.strip() == "":
        return "عذرا، نص المحاضرة فارغ"

    prompt = f"""
    اقرأ نص المحاضرة التالي بعناية، ثم قم بتوليد أسئلة مراجعة شاملة:
    1. أسئلة اختيار من متعدد (MCQs) مع تحديد الإجابة الصحيحة
    2. أسئلة مقالية قصيرة مع الإجابة النموذجية

    نص المحاضرة:
    {lecture_text}
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"حدث خطأ: {e}"
