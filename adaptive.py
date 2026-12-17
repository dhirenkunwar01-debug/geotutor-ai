
class AdaptiveLearning:

    def __init__(self):
        self.levels = ["Easy", "Medium", "Hard"]
        self.current_level = 0
        self.correct_answers = 0
        self.incorrect_answers = 0
        self.total_questions = 0

    def get_difficulty(self):
        return self.levels[self.current_level]

    def update_difficulty(self, is_correct):
        self.total_questions += 1

        if is_correct:
            self.correct_answers += 1

            if self.current_level < 2:
                self.current_level += 1

        else:
            self.incorrect_answers += 1

            if self.current_level > 0:
                self.current_level -= 1

        return self.get_difficulty()

    def get_accuracy(self):
        if self.total_questions == 0:
            return 0

        return (self.correct_answers /
                self.total_questions) * 100

    def get_progress(self):
        return {
            "Total Questions": self.total_questions,
            "Correct Answers": self.correct_answers,
            "Incorrect Answers": self.incorrect_answers,
            "Accuracy": round(self.get_accuracy(), 2),
            "Current Difficulty": self.get_difficulty()
        }
