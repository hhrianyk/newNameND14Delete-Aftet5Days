from customtkinter import *

window = CTk()
window.geometry("300x400")
window.title("Logika")
window.configure(fg_color="green")

btn2 = CTkButton(window,text="CLICK  2")
btn2.pack(pady=20)
text = CTkLabel(window, text="Logika", text_color="white",font=("Arial", 20))
text.pack(pady=20)
btn = CTkButton(window,text="CLICK ME",fg_color="Blue",font=("Arial", 60))
btn.pack(pady=20)

window.mainloop()