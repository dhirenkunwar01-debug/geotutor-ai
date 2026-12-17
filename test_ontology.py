
from owlready2 import get_ontology
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from collections import Counter
import re
import shutil
import sys

# Load the ontology
ontology_path = Path(__file__).resolve().parent / "geometry.owl"

with open(ontology_path, "rb") as ontology_file:
    onto = get_ontology(
        "http://www.geotutor.org/ontology/geometry"
    ).load(fileobj=ontology_file)

print("=" * 65)
print("GEOTUTOR AI - FINAL ONTOLOGY VALIDATION")
print("=" * 65)

questions = list(onto.Question.instances())
difficulty_counts = Counter()
errors = []
corrections = []

fix_rounding = "--fix-rounding" in sys.argv

known_rounding_errors = {
    "CircleQuestion7": (Decimal("132.66"), Decimal("132.67")),
    "CircleQuestion8": (Decimal("490.62"), Decimal("490.63"))
}

for question in sorted(questions, key=lambda q: q.name):

    try:
        # Validate required ontology properties
        assert question.questionText, "Missing question text"
        assert question.correctAnswer, "Missing correct answer"
        assert question.hasDifficulty, "Missing difficulty"
        assert question.hasShape, "Missing shape"
        assert question.hintText, "Missing hint"
        assert question.hasFeedback, "Missing feedback"

        shape = question.hasShape[0]
        difficulty = question.hasDifficulty[0].name

        assert shape.hasFormula, "Missing formula relationship"
        assert shape.hasFormula[0].formulaExpression, "Missing formula"

        difficulty_counts[difficulty] += 1

        # Extract dimensions from question text
        dimensions = [
            Decimal(value)
            for value in re.findall(
                r"(\d+(?:\.\d+)?)\s*cm\b",
                question.questionText[0]
            )
        ]

        # Independently calculate the expected answer
        if shape.name == "SquareShape":
            expected = dimensions[0] ** 2

        elif shape.name == "RectangleShape":
            expected = dimensions[0] * dimensions[1]

        elif shape.name == "TriangleShape":
            expected = dimensions[0] * dimensions[1] / 2

        elif shape.name == "CircleShape":
            expected = Decimal("3.14") * dimensions[0] ** 2

        else:
            raise ValueError("Unknown geometric shape")

        expected = expected.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        stored = Decimal(str(question.correctAnswer[0]))

        if stored == expected:
            print(f"PASS: {question.name} | Answer: {expected}")

        elif (
            fix_rounding
            and known_rounding_errors.get(question.name)
            == (stored, expected)
        ):
            corrections.append((question, stored, expected))
            print(
                f"CORRECTION READY: {question.name} | "
                f"{stored} -> {expected}"
            )

        else:
            errors.append(
                f"{question.name}: Stored {stored}, expected {expected}"
            )
            print(f"FAIL: {errors[-1]}")

    except Exception as error:
        errors.append(f"{question.name}: {error}")
        print(f"FAIL: {errors[-1]}")

# Validate question count
if len(questions) != 24:
    errors.append("Expected exactly 24 questions")

# Validate difficulty distribution
expected_distribution = {
    "Easy": 8,
    "Medium": 8,
    "Hard": 8
}

if dict(difficulty_counts) != expected_distribution:
    errors.append("Incorrect difficulty distribution")

# Apply only recognised rounding corrections
if corrections and not errors:
    backup_path = ontology_path.with_name(
        "geometry_pre_rounding_backup.owl"
    )

    if not backup_path.exists():
        shutil.copy2(ontology_path, backup_path)

    for question, stored, expected in corrections:
        question.correctAnswer = [float(expected)]

    onto.save(file=str(ontology_path), format="rdfxml")

    print("\nRounding corrections saved.")
    print("Backup created:", backup_path.name)
    print("Run the validation again without --fix-rounding.")

# Display final results
print("\n" + "=" * 65)
print("FINAL VALIDATION SUMMARY")
print("=" * 65)

print("Total questions:", len(questions))
print("Easy questions:", difficulty_counts["Easy"])
print("Medium questions:", difficulty_counts["Medium"])
print("Hard questions:", difficulty_counts["Hard"])
print("Corrections applied:", len(corrections) if not errors else 0)
print("Errors detected:", len(errors))

if errors:
    print("\nVALIDATION FAILED")
    for error in errors:
        print("-", error)
    sys.exit(1)

elif corrections:
    print("\nCORRECTIONS SAVED - REVALIDATION REQUIRED")

else:
    print("\nALL ONTOLOGY AND MATHEMATICAL CHECKS PASSED!")

print("=" * 65)
