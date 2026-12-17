
from owlready2 import *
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

learner = AdaptiveLearning()
previous_question = None

print("=" * 50)
print("Welcome to GeoTutor AI")
print("Intelligent Geometry Tutoring System")
print("=" * 50)

print("Type 'hint' for assistance.")
print("Type 'exit' to finish your session.")

while True:

    difficulty = learner.get_difficulty()

    questions = [
        q for q in onto.Question.instances()
        if any(d.name == difficulty for d in q.hasDifficulty)
    ]

    if not questions:
        print("No questions available at this difficulty.")
        break

    # Avoid immediate repetition where possible
    alternatives = [
        q for q in questions if q != previous_question
    ]

    question = random.choice(alternatives or questions)
    previous_question = question

    # Retrieve knowledge directly from the ontology
    shape = question.hasShape[0]
    formula = shape.hasFormula[0].formulaExpression[0]
    hint = question.hintText[0]
    correct_answer = float(question.correctAnswer[0])

    print("\nCurrent Difficulty:", difficulty)
    print("Question:", question.questionText[0])

    exit_requested = False

    while True:

        user_input = input(
            "Enter answer, hint or exit: "
        ).strip()

        if user_input.lower() == "exit":
            exit_requested = True
            break

        if user_input.lower() == "hint":
            print("Hint:", hint)
            print("Formula:", formula)
            continue

        try:
            user_answer = float(user_input)

            if not math.isfinite(user_answer):
                print("Please enter a finite number.")
                continue

        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        is_correct = math.isclose(
            user_answer,
            correct_answer,
            rel_tol=0,
            abs_tol=0.005
        )

        new_difficulty = learner.update_difficulty(
            is_correct
        )

        accuracy = learner.get_accuracy()

        print("\nPersonalised Feedback:")

        if is_correct:

            if accuracy >= 80:
                print(
                    "Excellent work! You are demonstrating "
                    "a strong understanding of geometry."
                )
            else:
                print(
                    "Correct! Your understanding is improving. "
                    "Keep practising!"
                )

        else:
            print("Not quite. Review the calculation.")
            print("Hint:", hint)
            print("Formula:", formula)
            print("Correct answer:", correct_answer, "cm²")
            print("Keep practising. You can improve!")

        print("Next Difficulty:", new_difficulty)
        break

    if exit_requested:
        break

print("\n" + "=" * 50)
print("Learner Performance Summary")
print("=" * 50)

for key, value in learner.get_progress().items():
    print(f"{key}: {value}")

print("\nThank you for using GeoTutor AI!")
