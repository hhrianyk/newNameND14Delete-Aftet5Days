from customtkinter import *
from random import *

diff_password = 4
def generate_password():
    chars = [char for char in 'qwertyuiopasdfghjklzxcvbnm']
    spec_chars = [char for char in '!@#$%^&*()_+']
    available_value = []
    result = ''

    if l_chars_btn.get():
        available_value += chars
    if up_chars_btn.get():
        available_value += [char.upper() for char in chars]
    if spec_chars_btn.get():
        available_value += spec_chars
    if num_chars_btn.get():
        available_value += [str(i) for i in range(0, 10)]

    for i in range(diff_password):
        result += choice(available_value)
    password_entry.delete(0, 'end')
    password_entry.insert(0, result)

win = CTk()
win.geometry("400x400")
win.maxsize(400, 400)
win.title("GENERATEPASSWORD")
font = ("verdana", 30, "bold")

set_appearance_mode("dark")
set_default_color_theme("green")

password_entry = CTkEntry(win, width = 200, font = font)
password_entry.grid(column = 0, row = 0, padx = 10, pady = 10)

btn = CTkButton(win, text="Generate", command = generate_password)
btn.grid(column = 1, row = 0, padx = 10, pady = 10)

setting_frame = CTkFrame(win, width = 200, fg_color = "gray")
setting_frame.grid(column = 0, row =1, padx = 10, pady = 10)

l_chars_btn = CTkCheckBox(setting_frame, text = "Малі літери",width = 200)
l_chars_btn.pack(pady = 10)

up_chars_btn = CTkCheckBox(setting_frame, text = "Великі літери",width = 200)
up_chars_btn.pack(pady = 10)

spec_chars_btn = CTkCheckBox(setting_frame, text = "Спец символи",width = 200)
spec_chars_btn.pack(pady = 10)

num_chars_btn = CTkCheckBox(setting_frame, text = "Номери символи",width = 200)
num_chars_btn.pack(pady = 10)


win.mainloop()
