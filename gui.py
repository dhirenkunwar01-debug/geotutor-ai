
import tkinter as tk
from tkinter import ttk, messagebox
from owlready2 import get_ontology
from pathlib import Path
from adaptive import AdaptiveLearning
import random
import math

# Load ontology
ontology_path = Path(__file__).resolve().parent / "geometry.owl"

with open(ontology_path, "rb") as ontology_file:
    onto = get_ontology(
        "http://www.geotutor.org/ontology/geometry"
    ).load(fileobj=ontology_file)


class GeoTutorAI:

    def __init__(self, root):

        self.root = root
        self.root.title("GeoTutor AI")
        self.root.geometry("900x750")
        self.root.state("zoomed")
        self.root.configure(bg="#F1F5F9")

        self.learner = AdaptiveLearning()
        self.question = None
        self.previous_question = None
        self.answered = False

        self.create_interface()
        self.load_question()

    def create_interface(self):

        # Application header
        header = tk.Frame(self.root, bg="#172B46")
        header.pack(fill="x")

        tk.Label(
            header,
            text="GeoTutor AI",
            font=("Segoe UI", 26, "bold"),
            bg="#172B46",
            fg="white"
        ).pack(pady=(12, 0))

        tk.Label(
            header,
            text="Intelligent Geometry Tutoring System",
            font=("Segoe UI", 12),
            bg="#172B46",
            fg="#CBD5E1"
        ).pack(pady=(0, 12))

        # Learner statistics
        stats = tk.Frame(self.root, bg="#F1F5F9")
        stats.pack(fill="x", padx=25, pady=12)

        self.difficulty_var = tk.StringVar()
        self.accuracy_var = tk.StringVar()
        self.progress_var = tk.StringVar()

        for title, variable in [
            ("Learning Level", self.difficulty_var),
            ("Accuracy", self.accuracy_var),
            ("Questions Answered", self.progress_var)
        ]:

            card = tk.Frame(stats, bg="white")
            card.pack(
                side="left",
                expand=True,
                fill="both",
                padx=5
            )

            tk.Label(
                card,
                text=title,
                font=("Segoe UI", 10),
                bg="white",
                fg="#64748B"
            ).pack(pady=(8, 0))

            tk.Label(
                card,
                textvariable=variable,
                font=("Segoe UI", 18, "bold"),
                bg="white",
                fg="#172B46"
            ).pack(pady=(0, 8))

        # Main question panel
        panel = tk.Frame(self.root, bg="white")
        panel.pack(fill="x", padx=30, pady=5)

        self.question_label = tk.Label(
            panel,
            text="",
            font=("Segoe UI", 14, "bold"),
            wraplength=700,
            justify="center",
            bg="white",
            fg="#172B46"
        )
        self.question_label.pack(pady=12)

        # Geometry illustration
        self.canvas = tk.Canvas(
            panel,
            width=350,
            height=135,
            bg="white",
            highlightthickness=0
        )
        self.canvas.pack()

        tk.Label(
            panel,
            text="Illustration (not to scale)",
            font=("Segoe UI", 9),
            bg="white",
            fg="#64748B"
        ).pack()

        tk.Label(
            panel,
            text="Enter your answer in cm²:",
            font=("Segoe UI", 11),
            bg="white"
        ).pack(pady=(8, 3))

        self.answer_entry = ttk.Entry(
            panel,
            font=("Segoe UI", 14),
            justify="center",
            width=25
        )
        self.answer_entry.pack(pady=5)

        self.answer_entry.bind(
            "<Return>",
            lambda event: self.submit_answer()
        )

        buttons = tk.Frame(panel, bg="white")
        buttons.pack(pady=12)

        self.submit_button = tk.Button(
            buttons,
            text="Submit Answer",
            command=self.submit_answer,
            bg="#2563EB",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=15,
            relief="flat"
        )
        self.submit_button.pack(side="left", padx=5)

        self.hint_button = ttk.Button(
            buttons,
            text="Show Hint",
            command=self.show_hint
        )
        self.hint_button.pack(side="left", padx=5)

        self.next_button = ttk.Button(
            buttons,
            text="Next Question",
            command=self.load_question
        )
        self.next_button.pack(side="left", padx=5)

        # Feedback panel
        feedback_panel = tk.Frame(
            self.root,
            bg="white"
        )
        feedback_panel.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=8
        )
        feedback_panel.pack_propagate(False)

        tk.Label(
            feedback_panel,
            text="Personalised Feedback",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#172B46"
        ).pack(pady=(8, 3))

        self.feedback_label = tk.Label(
            feedback_panel,
            text="",
            font=("Segoe UI", 11),
            wraplength=700,
            justify="left",
            bg="white",
            fg="#334155"
        )
        self.feedback_label.pack(
            padx=15,
            pady=8
        )

        # Footer controls
        footer = tk.Frame(
            self.root,
            bg="#F1F5F9"
        )
        footer.pack(
        side="bottom",
        fill="x",
        padx=30,
        pady=8,
        before=feedback_panel
)

        ttk.Button(
            footer,
            text="Restart Session",
            command=self.restart_session
        ).pack(side="left")

        ttk.Button(
            footer,
            text="Exit Application",
            command=self.exit_application
        ).pack(side="right")

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.exit_application
        )

    def update_statistics(self):

        self.difficulty_var.set(
            self.learner.get_difficulty()
        )

        self.accuracy_var.set(
            f"{self.learner.get_accuracy():.1f}%"
        )

        self.progress_var.set(
            str(self.learner.total_questions)
        )

    def load_question(self):

        difficulty = self.learner.get_difficulty()

        questions = [
            q for q in onto.Question.instances()
            if any(
                d.name == difficulty
                for d in q.hasDifficulty
            )
        ]

        if not questions:
            messagebox.showerror(
                "Question Error",
                "No questions available at this difficulty."
            )
            return

        alternatives = [
            q for q in questions
            if q != self.previous_question
        ]

        self.question = random.choice(
            alternatives or questions
        )

        self.previous_question = self.question
        self.answered = False

        self.shape = self.question.hasShape[0]

        self.formula = (
            self.shape.hasFormula[0]
            .formulaExpression[0]
        )

        self.hint = self.question.hintText[0]

        self.correct_answer = float(
            self.question.correctAnswer[0]
        )

        self.question_label.config(
            text=self.question.questionText[0]
        )

        self.answer_entry.config(state="normal")
        self.answer_entry.delete(0, tk.END)
        self.answer_entry.focus_set()

        self.submit_button.config(state="normal")
        self.hint_button.config(state="normal")
        self.next_button.config(state="disabled")

        self.feedback_label.config(
            text="Enter your answer or request a hint.",
            fg="#334155"
        )

        self.draw_shape(self.shape.name)
        self.update_statistics()

    def draw_shape(self, shape):

        self.canvas.delete("all")

        fill = "#DBEAFE"
        outline = "#2563EB"

        if shape == "SquareShape":

            self.canvas.create_rectangle(
                115, 8, 235, 128,
                fill=fill,
                outline=outline,
                width=3
            )

        elif shape == "RectangleShape":

            self.canvas.create_rectangle(
                65, 20, 285, 115,
                fill=fill,
                outline=outline,
                width=3
            )

        elif shape == "TriangleShape":

            self.canvas.create_polygon(
                175, 8,
                65, 125,
                285, 125,
                fill=fill,
                outline=outline,
                width=3
            )

        elif shape == "CircleShape":

            self.canvas.create_oval(
                115, 8, 235, 128,
                fill=fill,
                outline=outline,
                width=3
            )

            self.canvas.create_line(
                175, 68, 235, 68,
                fill=outline,
                width=2
            )

    def show_hint(self):

        if self.answered:
            return

        self.feedback_label.config(
            text=(
                f"Hint: {self.hint}\n"
                f"Formula: {self.formula}"
            ),
            fg="#1D4ED8"
        )

    def submit_answer(self):

        if self.answered:
            return

        try:

            answer = float(
                self.answer_entry.get().strip()
            )

            if not math.isfinite(answer):
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Invalid Input",
                "Please enter a valid numerical answer."
            )
            return

        is_correct = math.isclose(
            answer,
            self.correct_answer,
            rel_tol=0,
            abs_tol=0.005
        )

        next_difficulty = (
            self.learner.update_difficulty(is_correct)
        )

        accuracy = self.learner.get_accuracy()

        if is_correct:

            if accuracy >= 80:
                feedback = (
                    "Excellent work! You are demonstrating "
                    "a strong understanding of geometry."
                )
            else:
                feedback = (
                    "Correct! Your understanding is improving. "
                    "Keep practising!"
                )

            colour = "#15803D"

        else:

            feedback = (
                "Not quite. Review the calculation.\n"
                f"Hint: {self.hint}\n"
                f"Formula: {self.formula}\n"
                f"Correct answer: {self.correct_answer} cm²\n"
                "Keep practising. You can improve!"
            )

            colour = "#B91C1C"

        feedback += (
            f"\nNext difficulty: {next_difficulty}"
        )

        self.feedback_label.config(
            text=feedback,
            fg=colour
        )

        self.answered = True

        self.answer_entry.config(state="disabled")
        self.submit_button.config(state="disabled")
        self.hint_button.config(state="disabled")
        self.next_button.config(state="normal")

        self.update_statistics()

    def restart_session(self):

        if messagebox.askyesno(
            "Restart Session",
            "Reset your current learning progress?"
        ):

            self.learner = AdaptiveLearning()
            self.previous_question = None
            self.load_question()

    def exit_application(self):

        progress = self.learner.get_progress()

        summary = "\n".join(
            f"{key}: {value}"
            for key, value in progress.items()
        )

        if messagebox.askyesno(
            "Learner Performance Summary",
            summary + "\n\nExit GeoTutor AI?"
        ):

            self.root.destroy()


if __name__ == "__main__":

    root = tk.Tk()
    app = GeoTutorAI(root)
    root.mainloop()
