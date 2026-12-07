import os
from ai_ connect import ask_ai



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

    return ask_ai(prompt)
