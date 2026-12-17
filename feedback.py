
class FeedbackSystem:

    def __init__(self):
        self.hints = {
            "SquareShape": "Multiply the side length by itself.",
            "RectangleShape": "Multiply the length by the width.",
            "TriangleShape": "Multiply the base by the height and divide by 2.",
            "CircleShape": "Multiply pi by the radius squared."
        }

        self.formulas = {
            "SquareShape": "Area = side x side",
            "RectangleShape": "Area = length x width",
            "TriangleShape": "Area = 0.5 x base x height",
            "CircleShape": "Area = pi x radius squared"
        }

    def get_hint(self, shape):
        return self.hints.get(
            shape, "Review the relevant area formula."
        )

    def get_formula(self, shape):
        return self.formulas.get(
            shape, "Formula not available."
        )

    def generate_feedback(self, shape, is_correct,
                          correct_answer, accuracy):

        if is_correct:
            if accuracy >= 80:
                return (
                    "Excellent work! You are demonstrating "
                    "a strong understanding of geometry."
                )

            return (
                "Correct! Your understanding is improving. "
                "Keep practising!"
            )

        return (
            "Not quite. Let's review the calculation.\n"
            f"Hint: {self.get_hint(shape)}\n"
            f"Formula: {self.get_formula(shape)}\n"
            f"Correct answer: {correct_answer} cm²\n"
            "Keep practising. You can improve!"
        )
