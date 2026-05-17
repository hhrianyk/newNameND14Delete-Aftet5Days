from customtkinter import *


class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("300x300")
        self.btn = CTkButton(self, text="Click me",width=50,height=200)
        self.btn.place(x=50, y=50)

        self.btn_adaptive()

    def btn_adaptive(self):
        self.btn.place(x = self.winfo_width()-self.btn.winfo_width(), y = self.winfo_height()-self.btn.winfo_height())
        self.after(50, self.btn_adaptive)


MainWindow().mainloop()