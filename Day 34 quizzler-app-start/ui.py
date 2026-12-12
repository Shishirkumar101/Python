from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface():

    def __init__(self , quiz_brain:QuizBrain):
        self.quiz_brain = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(bg=THEME_COLOR , padx=20 , pady=20)

        self.score = Label(text="Score: 0" , font=("Arial" , 20 , "bold") , bg=THEME_COLOR, fg="white")
        self.score.grid(column= 1 , row=0 , padx=20 , pady=20)

        self.canvas = Canvas(height=250 , width=300)
        self.question_text = self.canvas.create_text(150 , 125 , text="Question text goes here" , font=("Arial" , 20 , "italic"), fill=THEME_COLOR , width=280)
        self.canvas.grid(column=0 , row=1 , columnspan=2 , padx=20 , pady=20)

        false_button_image = PhotoImage(file="images/false.png")
        self.false_button = Button(image=false_button_image , highlightthickness=0, command= self.false_pressed)
        self.false_button.grid(column=0,row=2, padx=20 , pady=20)

        true_button_image = PhotoImage(file="images/true.png")
        self.true_button = Button(image=true_button_image , highlightthickness=0 , command= self.true_pressed )
        self.true_button.grid(column=1 , row=2 , padx=20 , pady=20)  

        self.get_next_question()      

        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(bg="white")
        self.score.config(text=f"Score : {self.quiz_brain.score}")
        if self.quiz_brain.still_has_questions():
            q_text = self.quiz_brain.next_question()
            self.canvas.itemconfig(self.question_text , text = q_text)
        else:
            self.canvas.itemconfig(self.question_text , text="You have reached the end of the quiz")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def true_pressed(self):
        self.give_feedback(self.quiz_brain.check_answer("True"))
        

    def false_pressed(self):
        self.give_feedback(self.quiz_brain.check_answer("False"))


    def give_feedback(self , is_right):
        if is_right:
            self.canvas.config( bg="green")
        else:
            self.canvas.config( bg="red")
        self.window.after(500 , self.get_next_question)