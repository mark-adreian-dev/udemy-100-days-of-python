from art import trophy

class QuizBrain: 

    def __init__(self, question_list):
        self.question_list = question_list
        self.question_number = 0
        self.score = 0

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        answer = self.get_user_answer(current_question)
        self.check_answer(answer, current_question.answer)

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            print("You got it right!\n")
        else:
            print("That's wrong.\n")

    def get_user_answer(self, question):
        ANSWERS = ["true", "false"]
        user_answer = input(f"Q{self.question_number}: {question.question} (True/False): ")
        if(user_answer not in ANSWERS):
            print("Please enter a valid answer (True/False).")
            return self.get_user_answer(question)
        
        return user_answer

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def show_score(self):
        print(trophy)
        print(f"Your final score is: {self.score}/{len(self.question_list)}")