
from feedback import FeedbackSystem

feedback = FeedbackSystem()

print("GeoTutor AI - Personalised Feedback Test")

print("\nTest 1: High-performing learner")
print(feedback.generate_feedback(
    "SquareShape", True, 25, 90
))

print("\nTest 2: Improving learner")
print(feedback.generate_feedback(
    "RectangleShape", True, 32, 60
))

print("\nTest 3: Incorrect triangle answer")
print(feedback.generate_feedback(
    "TriangleShape", False, 30, 50
))

print("\nTest 4: Circle hint")
print(feedback.get_hint("CircleShape"))

print("\nTest 5: Square formula")
print(feedback.get_formula("SquareShape"))
