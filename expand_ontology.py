
from owlready2 import get_ontology
from pathlib import Path
import shutil
import math

# Locate ontology
folder = Path(__file__).resolve().parent
ontology_path = folder / "geometry.owl"
backup_path = folder / "geometry_backup.owl"

# Preserve the original ontology
if not backup_path.exists():
    shutil.copy2(ontology_path, backup_path)
    print("Ontology backup created.")

# Load existing ontology
with open(ontology_path, "rb") as ontology_file:
    onto = get_ontology(
        "http://www.geotutor.org/ontology/geometry"
    ).load(fileobj=ontology_file)

# Reusable question creation function
def add_question(name, text, answer, shape,
                 difficulty, hint):

    if onto[name] is not None:
        print("Already exists:", name)
        return

    question = onto.Question(name)

    question.questionText = [text]
    question.correctAnswer = [float(answer)]
    question.hasShape = [onto[shape]]
    question.hasDifficulty = [onto[difficulty]]
    question.hasFeedback = [onto.CorrectFeedback]
    question.hintText = [hint]

    print("Added:", name)


square_hint = "Multiply the side length by itself."
rectangle_hint = "Multiply the length by the width."
triangle_hint = (
    "Multiply the base by the perpendicular "
    "height and divide by 2."
)
circle_hint = "Multiply 3.14 by the radius squared."

# EASY QUESTIONS: 6 additional questions

for number, side in enumerate([3, 6, 9], start=2):

    add_question(
        f"SquareQuestion{number}",
        f"Find the area of a square with a "
        f"side length of {side} cm.",
        side ** 2,
        "SquareShape",
        "Easy",
        square_hint
    )

for number, (length, width) in enumerate(
    [(5, 3), (7, 4), (10, 6)], start=2
):

    add_question(
        f"RectangleQuestion{number}",
        f"Find the area of a rectangle with a "
        f"length of {length} cm and a width "
        f"of {width} cm.",
        length * width,
        "RectangleShape",
        "Easy",
        rectangle_hint
    )

# MEDIUM QUESTIONS: 7 additional questions

for number, (base, height) in enumerate(
    [(8, 5), (12, 7), (9, 6), (15, 8)],
    start=2
):

    add_question(
        f"TriangleQuestion{number}",
        f"Find the area of a triangle with a "
        f"base of {base} cm and a perpendicular "
        f"height of {height} cm.",
        0.5 * base * height,
        "TriangleShape",
        "Medium",
        triangle_hint
    )

for number, side in enumerate(
    [4.5, 7.5, 12.5], start=5
):

    add_question(
        f"SquareQuestion{number}",
        f"Find the area of a square with a "
        f"side length of {side} cm.",
        side ** 2,
        "SquareShape",
        "Medium",
        square_hint
    )

# HARD QUESTIONS: 7 additional questions

for number, radius in enumerate(
    [3, 5, 8, 10, 4.5, 6.5, 12.5],
    start=2
):

    add_question(
        f"CircleQuestion{number}",
        f"Find the area of a circle with a "
        f"radius of {radius} cm. Use pi = 3.14. "
        f"Round your answer to 2 decimal places.",
        round(3.14 * radius ** 2, 2),
        "CircleShape",
        "Hard",
        circle_hint
    )

# Validate ontology questions before saving
questions = list(onto.Question.instances())

counts = {
    "Easy": 0,
    "Medium": 0,
    "Hard": 0
}

for question in questions:

    assert question.questionText
    assert question.correctAnswer
    assert question.hasShape
    assert question.hasDifficulty
    assert question.hasFeedback
    assert question.hintText

    assert math.isfinite(
        float(question.correctAnswer[0])
    )

    shape = question.hasShape[0]

    assert shape.hasFormula
    assert shape.hasFormula[0].formulaExpression

    difficulty = question.hasDifficulty[0].name
    counts[difficulty] += 1

assert len(questions) == 24
assert all(count == 8 for count in counts.values())

# Save only after successful validation
onto.save(
    file=str(ontology_path),
    format="rdfxml"
)

print("\n" + "=" * 50)
print("GeoTutor AI - Question Bank Summary")
print("=" * 50)

for difficulty, count in counts.items():
    print(f"{difficulty}: {count}")

print("Total questions:", len(questions))
print("Ontology successfully expanded!")
print("All knowledge checks passed!")
