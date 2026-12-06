from ai_connect import ask_ai


def explain_words(text):
    if not text or not text.strip():
        return "من فضلك ارفع ملف المحاضرة أو أدخل النص أولاً."

    prompt = (
        "هات الكلمات والمصطلحات الصعبة أو المهمة من نص المحاضرة التالي "
        "واشرحها ببساطة في نقاط:\n\n"
        f"{text}"
    )
    return ask_ai(prompt)
