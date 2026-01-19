from tkinter import *
import random

root = Tk()
root.title("Rock, Paper, Scissors")
root.geometry("400x300")

Label(text = "Rock, Paper or Scissors", fg = "black", bg = "white", height = 2, width = 30)
Entry(fg = "black", bg = "white", width = 30)

Label(text = "The computer chose:", fg = "black", bg = "white", height = 2, width = 30)
Label(root, text=random.choice(["Rock", "Paper", "Scissors"])).pack()
Label(text = "You chose:", fg = "black", bg = "white", height = 2, width = 30)
Entry(fg = "black", bg = "white", width = 30)

Label.pack()
root.mainloop()