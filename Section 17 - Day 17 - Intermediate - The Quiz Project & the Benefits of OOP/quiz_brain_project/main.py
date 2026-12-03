from quiz_brain import QuizBrain
from art import logo, trophy
from data import question_data
from question_model import Question

question_bank = [Question(question["text"], question["answer"]) for question in question_data]
quiz = QuizBrain(question_bank)

print(logo)
while quiz.still_has_questions():
    quiz.next_question()

quiz.show_score()