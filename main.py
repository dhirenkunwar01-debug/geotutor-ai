
from owlready2 import *
from pathlib import Path

# Locate the ontology file
ontology_path = Path(__file__).resolve().parent / "geometry.owl"

# Load the ontology
with open(ontology_path, "rb") as ontology_file:
    onto = get_ontology(
        "http://www.geotutor.org/ontology/geometry"
    ).load(fileobj=ontology_file)

print("GeoTutor AI")
print("Ontology loaded successfully!")

# Display ontology classes
print("\nOntology Classes:")

for cls in onto.classes():
    print(cls.name)

# Display ontology individuals
print("\nOntology Individuals:")

for individual in onto.individuals():
    print(individual.name)



# Retrieve questions from the ontology
print("\nAvailable Questions:")

for question in onto.Question.instances():
    print("\nQuestion ID:", question.name)
    print("Question:", question.questionText)
    print("Correct Answer:", question.correctAnswer)
    print("Shape:", [s.name for s in question.hasShape])
    print("Difficulty:", [d.name for d in question.hasDifficulty])



# Automatic answer evaluation
import math

print("\n" + "=" * 40)
print("Welcome to GeoTutor AI")
print("=" * 40)

questions = list(onto.Question.instances())

if questions:
    question = questions[0]

    print("\nQuestion:", question.questionText[0])

    try:
        user_answer = float(input("Enter your answer: "))
        correct_answer = float(question.correctAnswer[0])

        if math.isclose(user_answer, correct_answer,
                        rel_tol=0, abs_tol=0.005):
            print("Correct! Well done!")
        else:
            print("Incorrect. Keep practising!")
            print("The correct answer is:", correct_answer)

    except ValueError:
        print("Invalid input. Please enter a number.")

else:
    print("No questions found in the ontology.")
