from pdf_reader import read_pdf
from file_reader import read_word_file
from summarize import summarize_text
from questions import generate_review_questions
from screen import run_app

def main():
    print("Welcome to AI Project")
    file_path = input("Enter file path: ")
    if file_path.endswith(".pdf"):
        text = read_pdf(file_path)
    else:
        text = read_word_file(file_path)

    print("\n--- Summary ---")
    summary = summarize_text(text)
    print(summary)

    print("\n--- Questions ---")
    questions = generate_review_questions(text)
    print(questions)

if __name__ == "__main__":
    main()
