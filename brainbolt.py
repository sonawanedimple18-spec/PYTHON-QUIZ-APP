import tkinter as tk
import random
import os

# ---------------- Questions ----------------
QUESTIONS = [
    {"q": "What does AI stand for?",
     "options": ["Automated Internet", "Artificial Intelligence", "Advanced Input", "Applied Integration"],
     "answer": "Artificial Intelligence"},
    {"q": "Which programming language is most widely used for AI and Machine Learning?",
     "options": ["Python", "COBOL", "Swift", "PHP"],
     "answer": "Python"},
    {"q": "What does CPU stand for?",
     "options": ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Core Power Unit"],
     "answer": "Central Processing Unit"},
    {"q": "Which of these is a machine learning library developed by Google?",
     "options": ["Django", "TensorFlow", "Flask", "Bootstrap"],
     "answer": "TensorFlow"},
    {"q": "Which data structure follows the LIFO (Last In, First Out) principle?",
     "options": ["Queue", "Array", "Stack", "Graph"],
     "answer": "Stack"},
    {"q": "What does NLP stand for in AI?",
     "options": ["Neural Logic Programming", "Natural Language Processing",
                 "Network Layer Protocol", "Numeric Learning Process"],
     "answer": "Natural Language Processing"},
    {"q": "What is the time complexity of Binary Search?",
     "options": ["O(n)", "O(n^2)", "O(log n)", "O(1)"],
     "answer": "O(log n)"},
    {"q": "Which neural network architecture powers modern chatbots like ChatGPT?",
     "options": ["Transformer", "Perceptron only", "Decision Tree", "K-Means"],
     "answer": "Transformer"},
    {"q": "Which hardware is commonly used to speed up neural network training?",
     "options": ["Hard Disk", "GPU", "Keyboard", "Monitor"],
     "answer": "GPU"},
    {"q": "Who is known as the 'Father of Artificial Intelligence'?",
     "options": ["Bill Gates", "Tim Berners-Lee", "John McCarthy", "Steve Jobs"],
     "answer": "John McCarthy"},
]

TIME_LIMIT = 10      # seconds per question
BONUS_TIME = 5       # seconds added by the +5 sec lifeline
HIGH_SCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "highscore.txt")

# ---------------- Colors ----------------
BG = "#1e1e2e"
CARD = "#2a2a3d"
TEXT = "#ffffff"
ACCENT = "#7aa2f7"
GREEN = "#2ecc71"
RED = "#e74c3c"
GRAY = "#555577"
GOLD = "#f1c40f"


# ---------------- High score helpers ----------------
def load_high_score():
    try:
        with open(HIGH_SCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score):
    try:
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(score))
    except OSError:
        pass


class BrainBolt:
    def __init__(self, root):
        self.root = root
        self.root.title("BrainBolt - AI & CS Challenge")
        self.root.geometry("700x600")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.timer_id = None
        self.best = load_high_score()
        self.show_start()

    # ---------- helpers ----------
    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def cancel_timer(self):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

    # ---------- start screen ----------
    def show_start(self):
        self.cancel_timer()
        self.clear()

        tk.Label(self.root, text="BrainBolt", font=("Arial", 36, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(80, 5))
        tk.Label(self.root, text="AI & Computer Science Challenge",
                 font=("Arial", 14), bg=BG, fg=TEXT).pack(pady=5)
        tk.Label(self.root,
                 text=f"{len(QUESTIONS)} questions  |  {TIME_LIMIT} seconds each  |  2 lifelines",
                 font=("Arial", 12), bg=BG, fg=TEXT).pack(pady=5)
        tk.Label(self.root, text=f"Best score: {self.best} / {len(QUESTIONS)}",
                 font=("Arial", 14, "bold"), bg=BG, fg=GOLD).pack(pady=15)
        tk.Button(self.root, text="Start Quiz", font=("Arial", 16, "bold"),
                  bg=ACCENT, fg="black", width=15, command=self.start_quiz).pack(pady=20)

    def start_quiz(self):
        self.questions = random.sample(QUESTIONS, len(QUESTIONS))
        self.index = 0
        self.score = 0
        self.wrong = []            # (question, your answer or None, correct answer)
        self.used_5050 = False
        self.used_time = False
        self.show_question()

    # ---------- question screen ----------
    def show_question(self):
        self.clear()
        self.answered = False
        self.time_left = TIME_LIMIT
        data = self.questions[self.index]

        options = data["options"][:]
        random.shuffle(options)

        top = tk.Frame(self.root, bg=BG)
        top.pack(fill="x", padx=30, pady=(20, 5))
        tk.Label(top, text=f"Question {self.index + 1} of {len(self.questions)}",
                 font=("Arial", 12), bg=BG, fg=TEXT).pack(side="left")
        self.timer_label = tk.Label(top, text=f"Time: {self.time_left}s",
                                    font=("Arial", 14, "bold"), bg=BG, fg=GREEN)
        self.timer_label.pack(side="right")

        tk.Label(self.root, text=data["q"], font=("Arial", 18, "bold"),
                 bg=BG, fg=TEXT, wraplength=630, justify="center").pack(pady=(20, 20))

        self.option_buttons = {}
        for opt in options:
            btn = tk.Button(self.root, text=opt, font=("Arial", 14), bg=CARD, fg=TEXT,
                            activebackground=GRAY, activeforeground=TEXT, width=40,
                            disabledforeground="#888888",
                            command=lambda o=opt: self.check_answer(o))
            btn.pack(pady=5)
            self.option_buttons[opt] = btn

        # lifelines
        life = tk.Frame(self.root, bg=BG)
        life.pack(pady=(12, 0))
        self.btn_5050 = tk.Button(life, text="50/50", font=("Arial", 12, "bold"),
                                  bg=GOLD, fg="black", width=10, command=self.use_5050,
                                  state="disabled" if self.used_5050 else "normal")
        self.btn_5050.pack(side="left", padx=8)
        self.btn_time = tk.Button(life, text=f"+{BONUS_TIME} sec", font=("Arial", 12, "bold"),
                                  bg=GOLD, fg="black", width=10, command=self.use_time,
                                  state="disabled" if self.used_time else "normal")
        self.btn_time.pack(side="left", padx=8)

        self.feedback = tk.Label(self.root, text="", font=("Arial", 14, "bold"),
                                 bg=BG, fg=TEXT, wraplength=630)
        self.feedback.pack(pady=10)

        is_last = self.index == len(self.questions) - 1
        self.next_btn = tk.Button(self.root, text="Submit" if is_last else "Next",
                                  font=("Arial", 14, "bold"), bg=ACCENT, fg="black",
                                  width=12, state="disabled", command=self.next_question)
        self.next_btn.pack(pady=5)

        self.timer_id = self.root.after(1000, self.tick)

    # ---------- lifelines ----------
    def use_5050(self):
        if self.answered or self.used_5050:
            return
        self.used_5050 = True
        correct = self.questions[self.index]["answer"]
        wrong_options = [o for o in self.option_buttons if o != correct]
        for opt in random.sample(wrong_options, 2):
            self.option_buttons[opt].config(state="disabled", bg=GRAY)
        self.btn_5050.config(state="disabled")

    def use_time(self):
        if self.answered or self.used_time:
            return
        self.used_time = True
        self.time_left += BONUS_TIME
        self.timer_label.config(text=f"Time: {self.time_left}s", fg=GREEN)
        self.btn_time.config(state="disabled")

    def lock_lifelines(self):
        self.btn_5050.config(state="disabled")
        self.btn_time.config(state="disabled")

    # ---------- timer and answers ----------
    def tick(self):
        if self.answered:
            return
        self.time_left -= 1
        color = RED if self.time_left <= 3 else GREEN
        self.timer_label.config(text=f"Time: {self.time_left}s", fg=color)

        if self.time_left <= 0:
            self.time_up()
        else:
            self.timer_id = self.root.after(1000, self.tick)

    def check_answer(self, choice):
        if self.answered:
            return
        self.answered = True
        self.cancel_timer()
        self.lock_lifelines()

        data = self.questions[self.index]
        correct = data["answer"]
        if choice == correct:
            self.score += 1
            self.option_buttons[choice].config(bg=GREEN, fg="black")
            self.feedback.config(text="Correct!", fg=GREEN)
        else:
            self.wrong.append((data["q"], choice, correct))
            self.option_buttons[choice].config(bg=RED, fg="white")
            self.option_buttons[correct].config(bg=GREEN, fg="black")
            self.feedback.config(text=f"Wrong! Correct answer: {correct}", fg=RED)

        self.next_btn.config(state="normal")

    def time_up(self):
        self.answered = True
        self.cancel_timer()
        self.lock_lifelines()

        data = self.questions[self.index]
        correct = data["answer"]
        self.wrong.append((data["q"], None, correct))
        self.option_buttons[correct].config(bg=GREEN, fg="black")
        self.feedback.config(text=f"Time's up! Correct answer: {correct}", fg=RED)
        self.next_btn.config(state="normal")

    def next_question(self):
        self.cancel_timer()
        self.index += 1
        if self.index < len(self.questions):
            self.show_question()
        else:
            self.finish_quiz()

    # ---------- result screen ----------
    def finish_quiz(self):
        self.new_best = self.score > self.best
        if self.new_best:
            self.best = self.score
            save_high_score(self.best)
        self.show_result()

    def show_result(self):
        self.clear()
        total = len(self.questions)
        percent = int(self.score / total * 100)

        if percent == 100:
            msg = "Perfect score!"
        elif percent >= 70:
            msg = "Great job!"
        elif percent >= 40:
            msg = "Good try, keep learning!"
        else:
            msg = "Don't give up, try again!"

        tk.Label(self.root, text="Quiz Completed!", font=("Arial", 30, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(60, 10))
        tk.Label(self.root, text=f"Your Score: {self.score} / {total}",
                 font=("Arial", 24, "bold"), bg=BG, fg=TEXT).pack(pady=8)
        tk.Label(self.root, text=f"{percent}%  -  {msg}", font=("Arial", 16),
                 bg=BG, fg=GREEN).pack(pady=8)

        if self.new_best:
            tk.Label(self.root, text="New high score!", font=("Arial", 16, "bold"),
                     bg=BG, fg=GOLD).pack(pady=4)
        else:
            tk.Label(self.root, text=f"Best score: {self.best} / {total}",
                     font=("Arial", 14), bg=BG, fg=GOLD).pack(pady=4)

        if self.wrong:
            tk.Button(self.root, text="Review mistakes", font=("Arial", 14, "bold"),
                      bg=GOLD, fg="black", width=18,
                      command=self.show_review).pack(pady=(25, 8))
        tk.Button(self.root, text="Restart Quiz", font=("Arial", 14, "bold"),
                  bg=ACCENT, fg="black", width=18, command=self.start_quiz).pack(pady=8)
        tk.Button(self.root, text="Exit", font=("Arial", 14), bg=GRAY, fg="white",
                  width=18, command=self.root.destroy).pack(pady=8)

    # ---------- review screen ----------
    def show_review(self):
        self.clear()

        tk.Label(self.root, text="Review your mistakes", font=("Arial", 24, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(20, 10))

        frame = tk.Frame(self.root, bg=BG)
        frame.pack(fill="both", expand=True, padx=30)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")

        box = tk.Text(frame, wrap="word", bg=CARD, fg=TEXT, font=("Arial", 12),
                      relief="flat", padx=12, pady=12, yscrollcommand=scrollbar.set)
        box.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=box.yview)

        box.tag_config("q", font=("Arial", 12, "bold"), foreground=TEXT)
        box.tag_config("bad", foreground=RED)
        box.tag_config("good", foreground=GREEN)

        for n, (question, yours, correct) in enumerate(self.wrong, start=1):
            box.insert("end", f"{n}. {question}\n", "q")
            if yours is None:
                box.insert("end", "Your answer: no answer (time's up)\n", "bad")
            else:
                box.insert("end", f"Your answer: {yours}\n", "bad")
            box.insert("end", f"Correct answer: {correct}\n\n", "good")
        box.config(state="disabled")

        tk.Button(self.root, text="Back", font=("Arial", 14, "bold"), bg=ACCENT,
                  fg="black", width=12, command=self.show_result).pack(pady=15)


if __name__ == "__main__":
    root = tk.Tk()
    app = BrainBolt(root)
    root.mainloop()