import os
from google import genai


def ask_ai(prompt: str) -> str:
    """يبعت prompt لـ Gemini ويرجع النص الناتج."""
    if not prompt or not prompt.strip():
        return ""

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY غير موجود. برجاء ضبط متغير البيئة GEMINI_API_KEY.")

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
    )
    return (response.text or "").strip()
