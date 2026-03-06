class QuizBrain:

    def __init__(self, q_list):
        self.question_number = 0
        self.score = 0
        self.question_list  = q_list

    def still_has_question(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        curr_question = self.question_list[self.question_number]
        self.question_number += 1
        print(f"Quiz Category\n{curr_question.category}")
        user_answer = input(f"Question {self.question_number}: {curr_question.text} (True/False): ")
        self.check_answer(user_answer, curr_question.answer)
        # if curr_question.answer
    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print("Correct!")
            self.score += 1
            print(f"Your score is {self.score}/{self.question_number}")
            print('\n')
        else:
            print("Incorrect!")
            print("Correct answer: ", correct_answer)
            print(f"Your score is {self.score}/{self.question_number}")
            print('\n')
