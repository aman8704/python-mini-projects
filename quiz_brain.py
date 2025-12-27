class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0
        self.score = 0
        self.question_list = question_list

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        current_question = self.question_list[self.question_number]

        while True:   # keep asking until valid input
            user_answer = input(
                f"Q.{self.question_number + 1}: {current_question.text} (True/False): "
            ).strip()

            if user_answer.lower() in ["true", "false"]:
                break
            else:
                print("Invalid input! Please enter only True or False.\n")

        self.question_number += 1
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            print("Correct!")
        else:
            print("Wrong!")

        print(f"Correct answer: {correct_answer}")
        print(f"Current score: {self.score}/{self.question_number}\n")
