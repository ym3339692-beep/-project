import os
import google.generativeai as genai

def ask_ai(prompt: str) -> str:
    if not prompt or not prompt.strip():
        return ""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found ")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)
    return (response.text or "").strip()
