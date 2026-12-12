from tkinter import *
import pandas
from random import randint, choice

timer = None
BACKGROUND_COLOR = "#B1DDC6"
try:
    file = pandas.read_csv("data/words_to_learn.csv")
except FileExistsError:
    file = pandas.read_csv("data/french_words.csv")
finally:
    data = file.to_dict(orient="records")

current_card = {}

def flip_card():
    canvas.itemconfig(card_canvas , image = card_back_img)
    canvas.itemconfig(title_text , text="English", fill="white")
    canvas.itemconfig(word_text, text=current_card["English"], fill="White")
    

def next_card():
    global current_card , flip_timer
    window.after_cancel(flip_timer)
    if len(data) > 0:
        current_card = choice(data)
        canvas.itemconfig(card_canvas , image = card_front_img)
        canvas.itemconfig(title_text , fill="black" , text = "French")
        canvas.itemconfig(word_text , fill="black" , text = current_card["French"])
        window.after(3000,flip_card)
    

def remove_card():
    data.remove(current_card)
    words_to_learn = pandas.DataFrame(data)
    words_to_learn.to_csv("data/words_to_learn.csv" , index=False)
    next_card()



# Window

window = Tk()
window.title("Flash Card Project")
window.config(padx=50,pady=50, bg=BACKGROUND_COLOR)


flip_timer = window.after(3000,flip_card)

# Canvas

canvas = Canvas(height=526 , width=800 , bg=BACKGROUND_COLOR, highlightthickness=0)
card_back_img = PhotoImage(file = "images/card_back.png")
card_front_img = PhotoImage(file="images/card_front.png")
card_canvas = canvas.create_image(400 , 263 , image = card_front_img )
title_text = canvas.create_text(400 , 150 , text="Title", font=("Ariel",40, "italic"))
word_text = canvas.create_text(400 , 263 , text="word", font=("Ariel",60, "bold"))
canvas.grid(row=0 , column=0 , columnspan=2)


# Buttons

wrong_button_img = PhotoImage(file="images/wrong.png")
wrong_button = Button(image = wrong_button_img , highlightthickness=0 , command=next_card)
wrong_button.grid(row=1 , column=0)

right_button_img = PhotoImage(file="images/right.png")
right_button = Button(image = right_button_img , highlightthickness=0, command=remove_card)
right_button.grid(row=1 , column=1)

next_card()


window.mainloop()


