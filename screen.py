import threading
import tkinter as tk
from tkinter import filedialog, messagebox

# كل جزء من الفريق في ملف منفصل. لو ملف ناقص، البرنامج يفتح وبيظهر رسالة واضحة.
try:
    from pdf_reader import read_pdf
except ImportError:
    read_pdf = None

try:
    from file_reader import read_file
except ImportError:
    read_file = None

try:
    from summarize import summarize
except ImportError:
    summarize = None

try:
    from questions import make_questions
except ImportError:
    make_questions = None

try:
    from words import explain_words
except ImportError:
    explain_words = None


file_path = ""


def read_any_file(path):
    """PDF يروح لـ read_pdf، وWord وtxt يروحوا لـ read_file."""
    if path.lower().endswith(".pdf"):
        if read_pdf is None:
            raise RuntimeError("ملف pdf_reader.py أو دالة read_pdf غير متاحة.")
        return read_pdf(path)

    if read_file is None:
        raise RuntimeError("ملف file_reader.py أو دالة read_file غير متاحة.")
    return read_file(path)


def run_app():
    global file_path

    window = tk.Tk()
    window.title("Smart Study Assistant")
    window.geometry("650x600")

    title_label = tk.Label(
        window,
        text="Smart Study Assistant",
        font=("Arial", 20, "bold"),
        pady=15,
    )
    title_label.pack()

    selected_file_label = tk.Label(
        window,
        text="لم يتم اختيار ملف بعد",
        font=("Arial", 10),
        fg="gray",
        wraplength=600,
    )
    selected_file_label.pack(pady=(0, 8))

    action_buttons = []

    def display_result(text):
        result_text.config(state="normal")
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, str(text), "rtl")

    def set_busy(busy):
        state = "disabled" if busy else "normal"
        upload_btn.config(state=state)
        for button in action_buttons:
            button.config(state=state)

    def upload_file():
        global file_path
        chosen_path = filedialog.askopenfilename(
            title="اختر ملف PDF أو Word أو نص",
            filetypes=[
                ("كل الملفات المدعومة", "*.pdf *.docx *.txt"),
                ("ملفات PDF", "*.pdf"),
                ("ملفات Word", "*.docx"),
                ("ملفات نصية", "*.txt"),
            ],
        )
        if chosen_path:
            file_path = chosen_path
            selected_file_label.config(text=f"الملف المختار: {file_path}", fg="black")
            for button in action_buttons:
                button.config(state="normal")

    def run_action(process_func, func_name):
        if not file_path:
            messagebox.showwarning("تنبيه", "من فضلك ارفع ملفاً أولاً.")
            return
        if process_func is None:
            messagebox.showerror("خطأ", f"الدالة {func_name} غير متاحة.")
            return

        set_busy(True)
        display_result("جارٍ المعالجة... من فضلك انتظر.")
        outcome = {}

        # الشغل التقيل (قراءة الملف + الذكاء الاصطناعي) في خيط منفصل
        # عشان الشاشة متهنجش وقت الانتظار.
        def worker():
            try:
                content = read_any_file(file_path)
                if not str(content).strip():
                    raise ValueError("لم يتم العثور على نص داخل الملف.")
                outcome["result"] = process_func(content)
            except Exception as e:
                outcome["error"] = str(e)

        thread = threading.Thread(target=worker, daemon=True)
        thread.start()

        def check_done():
            if thread.is_alive():
                window.after(150, check_done)
                return
            set_busy(False)
            if "error" in outcome:
                display_result("")
                messagebox.showerror("خطأ أثناء التنفيذ", outcome["error"])
            else:
                display_result(outcome.get("result", ""))

        window.after(150, check_done)

    upload_btn = tk.Button(
        window,
        text="ارفع ملف",
        font=("Arial", 12, "bold"),
        width=22,
        pady=6,
        command=upload_file,
    )
    upload_btn.pack(pady=(0, 12))

    actions_frame = tk.Frame(window)
    actions_frame.pack(pady=(0, 12))

    btn_summarize = tk.Button(
        actions_frame,
        text="لخّص",
        font=("Arial", 11),
        width=22,
        pady=5,
        state="disabled",
        command=lambda: run_action(summarize, "summarize"),
    )
    btn_summarize.pack(pady=3)

    btn_questions = tk.Button(
        actions_frame,
        text="أسئلة",
        font=("Arial", 11),
        width=22,
        pady=5,
        state="disabled",
        command=lambda: run_action(make_questions, "make_questions"),
    )
    btn_questions.pack(pady=3)

    btn_words = tk.Button(
        actions_frame,
        text="اشرح الكلمات",
        font=("Arial", 11),
        width=22,
        pady=5,
        state="disabled",
        command=lambda: run_action(explain_words, "explain_words"),
    )
    btn_words.pack(pady=3)

    action_buttons.extend([btn_summarize, btn_questions, btn_words])

    result_frame = tk.Frame(window)
    result_frame.pack(fill="both", expand=True, padx=15, pady=(5, 15))

    scrollbar = tk.Scrollbar(result_frame)
    scrollbar.pack(side="right", fill="y")

    result_text = tk.Text(
        result_frame,
        font=("Arial", 11),
        wrap="word",
        height=16,
        yscrollcommand=scrollbar.set,
    )
    result_text.tag_configure("rtl", justify="right")
    result_text.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=result_text.yview)

    window.mainloop()


if __name__ == "__main__":
    run_app()
