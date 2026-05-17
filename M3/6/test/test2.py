import base64#new
import io#new
import threading#new
from socket import socket, AF_INET, SOCK_STREAM#new

from customtkinter import *
from tkinter import filedialog#new
from PIL import Image #new


class MainWindow(CTk):
   def __init__(self):
       super().__init__()
       self.geometry('400x300')
       self.label = None
       # menu frame
       self.menu_frame = CTkFrame(self, width=30, height=300)
       self.menu_frame.pack_propagate(False)
       self.menu_frame.place(x=0, y=0)
       self.is_show_menu = False
       self.speed_animate_menu = -5
       self.btn = CTkButton(self, text='▶️', command=self.toggle_show_menu, width=30)
       self.btn.place(x=0, y=0)
       # main
       self.chat_field = CTkScrollableFrame(self)
       self.chat_field.place(x=0, y=0)
       self.message_entry = CTkEntry(self, placeholder_text='Введіть повідомлення:', height=40)
       self.message_entry.place(x=0, y=0)
       self.send_button = CTkButton(self, text='>', width=50, height=40, command=self.send_message)
       self.send_button.place(x=0, y=0)

       self.adaptive_ui()

       ##(Реалізувати за можливості) додати#new
       self.username = 'George'
       try:
           self.sock = socket(AF_INET, SOCK_STREAM)
           self.sock.connect(('localhost', 8080))
           hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату!\n"
           self.sock.send(hello.encode('utf-8'))
           threading.Thread(target=self.recv_message, daemon=True).start()
       except Exception as e:
           self.add_message(f"Не вдалося підключитися до сервера: {e}")
        # new


   def adaptive_ui(self):
       self.menu_frame.configure(height=self.winfo_height())
       self.chat_field.place(x=self.menu_frame.winfo_width())
       self.chat_field.configure(width=self.winfo_width() - self.menu_frame.winfo_width() - 20,
                                 height=self.winfo_height() - 40)

       self.send_button.place(x=self.winfo_width() - 50, y=self.winfo_height() - 40)
       self.message_entry.place(x=self.menu_frame.winfo_width(), y=self.send_button.winfo_y())
       self.message_entry.configure(
           width=self.winfo_width() - self.menu_frame.winfo_width() - self.send_button.winfo_width())

       self.after(50, self.adaptive_ui)

   # --- ЛОГІКА ПЕРЕМИКАННЯ МЕНЮ ---
   ##(Реалізувати обовяково)new
   def toggle_show_menu(self):
       if self.is_show_menu:
           # Якщо меню було відкрите → закриваємо
           self.is_show_menu = False
           self.speed_animate_menu *= -1  # Міняємо напрям анімації
           self.btn.configure(text='▶️')  # Змінюємо іконку кнопки
           self.show_menu()
       else:
           # Якщо меню було закрите → відкриваємо
           self.is_show_menu = True
           self.speed_animate_menu *= -1
           self.btn.configure(text='◀️')
           self.show_menu()

           # Створюємо внутрішні віджети меню
           self.label = CTkLabel(self.menu_frame, text='Імʼя')
           self.label.pack(pady=30)
           self.entry = CTkEntry(self.menu_frame)
           self.entry.pack()
        # Кнопка збереження
           self.save_button = CTkButton(self.menu_frame, text="Зберегти", command=self.save_name)
           self.save_button.pack()


   # --- АНІМАЦІЯ ВІДКРИТТЯ/ЗАКРИТТЯ МЕНЮ ---

   #(Реалізувати обовяково) #new
   def show_menu(self):
       # Змінюємо ширину меню
       self.menu_frame.configure(width=self.menu_frame.winfo_width() + self.speed_animate_menu)

       # Продовжуємо анімацію при відкритті (до 200px)
       if not self.menu_frame.winfo_width() >= 200 and self.is_show_menu:
           self.after(10, self.show_menu)

       # Продовжуємо анімацію при закритті (поки більше 40px)
       elif self.menu_frame.winfo_width() >= 40 and not self.is_show_menu:
           self.after(10, self.show_menu)
           # Видаляємо внутрішні віджети, коли меню згортається
           if self.label:
               self.label.destroy()
           if getattr(self, "entry", None):
               self.entry.destroy()
           if getattr(self, "save_button", None):
               self.save_button.destroy()

   #new
   def save_name(self):
       new_name = self.entry.get().strip()
       if new_name:
           self.username = new_name
           self.add_message(f"Ваш новий нік: {self.username}")



   ## (Реалізувати не обовяково) 1 показ повідомлення або зображення
   def add_message(self, message, img=None):
       message_frame = CTkFrame(self.chat_field, fg_color='grey')
       message_frame.pack(pady=5, anchor='w')
       wrapleng_size = self.winfo_width() - self.menu_frame.winfo_width() - 40

       if not img:
           CTkLabel(message_frame, text=message, wraplength=wrapleng_size,
                    text_color='white', justify='left').pack(padx=10, pady=5)
       else:
           CTkLabel(message_frame, text=message, wraplength=wrapleng_size,
                    text_color='white', image=img, compound='top',
                    justify='left').pack(padx=10, pady=5)

win = MainWindow()
win.mainloop()
