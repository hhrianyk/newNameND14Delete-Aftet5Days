
from customtkinter import *

class MainWindow(CTk):
   def  __init__(self):
       super().__init__ ()
       self.geometry('400x300')
       self.btn = CTkButton(self, text='Кнопка', width=50, height=10)
       self.btn.place(x=0, y=0)

       self.btn_adaptive()

   def btn_adaptive(self):

        self.btn.place(x=self.winfo_width()-self.btn.winfo_width(), y=self.winfo_height()-self.btn.winfo_height())

        self.after(1000, self.btn_adaptive)
win = MainWindow()
win.mainloop()

