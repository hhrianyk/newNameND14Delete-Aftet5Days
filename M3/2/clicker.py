from customtkinter import *

score = 0
def click():
    global score
    score += 1 + upgrade
    text.configure(text = str(score))

upgrade = 1
def clickUpgrade():
    global upgrade, score
    if score > 10:
        upgrade = upgrade + 1
        score -= 10
        text.configure(text="Score: " + str(score))

win = CTk()
win.geometry("400x300")
win.title("Clicker")

font = ("verdana", 30, "bold")
text = CTkLabel(win,text = "0", font = font)
text.pack(pady = 10)

btn = CTkButton(win, text = "Click ME", font = font,width=150, height = 150, command=click)
btn.pack(pady = 10)

btnUPG = CTkButton(win, text = "UPGRATE", font = font,width=150, height = 150, command=clickUpgrade)
btnUPG.pack(pady = 10)

win.mainloop()