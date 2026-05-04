class InvalidOptionError(Exception):
    pass
class Quiz:
    def __init__(self):
        self.question=[
            "1. Largest Planet?\nA. Earth\nB. Mars\nC. Jupiter",
            "2. 5+3=?\nA. 6\nB. 8\nC. 9",
            "3. Capital of India?\nA. Chennai\nB. Delhi\n C. Mumbai",
            "4. Sun rises in?\nA. West\nB. East\nC. North",
            "5. 10/2=?\nA. 2\nB. 5\n C. 10",
            "6. Python is a?\nA. Snake\nB. Language\n C. Car",
            "7. 3*3=?\nA. 6\n B. 9\nC. 12",
            "8. Water formula?\nA. CO2\nB. H2O\nC. O2",
        ]
        self.answers=['C','B','B','B','B','B','B','B']
        self.score=0
    def start_quiz(self):
        for i in range(len(self.question)):
            while True:
                try:
                    print("\n"+self.question[i])
                    user_ans=input("Enter option(A/B/C):").upper()
                    if user_ans not in ['A','B','C']:
                        raise InvalidOptionError
                    if user_ans == self.answers[i]:
                        print("Correct Answer")
                        self.score+=1
                    else:
                        print("Wrong Answer")
                    break
                except InvalidOptionError:
                    print("Invalid Option selected! Please enter A,B orC.")
    def display_score(self):
        print("\nFinal Score:",self.score,"/",len(self.question))
quiz=Quiz()
quiz.start_quiz()
quiz.display_score()