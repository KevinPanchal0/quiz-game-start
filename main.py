from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for question in question_data:
    question_text = question['question']
    question_answer = question['correct_answer']
    question_category = question['category']

    new_question = Question(text= question_text, answer= question_answer, category= question_category)

    question_bank.append(new_question)

quist_brain = QuizBrain(question_bank)

while quist_brain.still_has_question():
    quist_brain.next_question()

print(f"You have completed the quiz with {quist_brain.question_number} questions.")
print(f"Your final score is: {quist_brain.score}/{quist_brain.question_number}")
