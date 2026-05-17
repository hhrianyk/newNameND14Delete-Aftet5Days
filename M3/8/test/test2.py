import base64
import io
import threading
from socket import socket, AF_INET, SOCK_STREAM

from customtkinter import *
from PIL import Image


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


       self.bg_image = CTkImage(light_image=Image.open("send.png"), size=(50, 40))
       self.send_button = CTkButton(self, text='>', width=50, height=40, command=self.send_message,image=self.bg_image)
       self.send_button.place(x=0, y=0)

       self.bg_image = CTkImage(light_image=Image.open("img.png"), size=(50, 40))
       self.open_img_button = CTkButton(self, text='', width=50, height=40, command=self.open_image,image=self.bg_image)
       self.open_img_button.place(x=0, y=0)



       # додати
       self.username = 'George'
       try:
           self.sock = socket(AF_INET, SOCK_STREAM)
           self.sock.connect(('localhost', 8080))
           hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату!\n"
           self.sock.send(hello.encode('utf-8'))
           threading.Thread(target=self.recv_message, daemon=True).start()
       except Exception as e:
           self.add_message(f"Не вдалося підключитися до сервера: {e}",anchor='w')

       #new
       self.bind("<Return>", lambda e: self.send_message())
       self.avatar_img = CTkImage(
           light_image=Image.open("avatar.png"),
           size=(40, 40)
       )

       # --- ДОДАЄМО ФОНОВУ КАРТИНКУ ---
       self.bg_pil_image = Image.open("chat_bg.png")  # Замініть "background.png" на файл вашого фону
       self.bg_image_ctk = CTkImage(light_image=self.bg_pil_image, size=(400, 300))

       self.bg_label = CTkLabel(self, text="", image=self.bg_image_ctk)
       self.bg_label.place(x=0, y=0)
       self.bg_label.lower()  # Опускаємо фон під усі інші віджети

       # main (робимо chat_field прозорим)
       self.chat_field = CTkScrollableFrame(self, fg_color="transparent")
       self.chat_field.place(x=0, y=0)

   def adaptive_ui(self):
       self.menu_frame.configure(height=self.winfo_height())
       self.chat_field.place(x=self.menu_frame.winfo_width())
       self.chat_field.configure(width=self.winfo_width() - self.menu_frame.winfo_width() - 20,
                                 height=self.winfo_height() - 40)

       self.send_button.place(x=self.winfo_width() - 50, y=self.winfo_height() - 40)
       self.message_entry.place(x=self.menu_frame.winfo_width(), y=self.send_button.winfo_y())
       self.message_entry.configure(
           width=self.winfo_width() - self.menu_frame.winfo_width() - self.send_button.winfo_width())
       self.open_img_button.place(x=self.winfo_width() - 105, y=self.send_button.winfo_y())

       # --- АДАПТАЦІЯ РОЗМІРУ ФОНОВОЇ КАРТИНКИ ---
       current_w = self.winfo_width()
       current_h = self.winfo_height()

       # Змінюємо розмір картинки тільки якщо розмір вікна змінився
       if not hasattr(self, 'last_w') or self.last_w != current_w or self.last_h != current_h:
           if current_w > 10 and current_h > 10:  # Захист від помилок при згортанні вікна
               self.bg_image_ctk.configure(size=(current_w, current_h))
               self.bg_label.place(x=0, y=0, width=current_w, height=current_h)
               self.last_w = current_w
               self.last_h = current_h


       self.after(50, self.adaptive_ui)

   # --- ЛОГІКА ПЕРЕМИКАННЯ МЕНЮ ---
   #доробит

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

   # доробит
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

   # доробит
   def save_name(self):
       new_name = self.entry.get().strip()
       if new_name:
           self.username = new_name
           self.add_message(f"Ваш новий нік: {self.username}",anchor='w')



   #1 просто підключити
   #new
   def add_message(self, message, img=None, anchor='w',  is_me=False):
       message_frame = CTkFrame(self.chat_field, fg_color='grey')
       message_frame.pack(pady=5, anchor=anchor)
       wrapleng_size = self.winfo_width() - self.menu_frame.winfo_width() - 100

       if not img:
           CTkLabel(message_frame, text=message, wraplength=wrapleng_size,
                    text_color='white', justify='left').pack(padx=10, pady=5)
       else:
           CTkLabel(message_frame, text=message, wraplength=wrapleng_size,
                    text_color='white', image=img, compound='top',
                    justify='left').pack(padx=10, pady=5)



       row = CTkFrame(message_frame, fg_color="transparent")
       row.pack(anchor='w', fill='x')

       avatar = self.avatar_img

       # Аватар
       if not is_me:
           avatar_label = CTkLabel(row, image=avatar, text="")
           avatar_label.pack(side='left', padx=(0, 5), pady=(5, 0), anchor='n')



   # 2 підключення до кнопки
   def send_message(self):
       message = self.message_entry.get()
       if message:
           self.add_message(f"{self.username}: {message}")
           data = f"TEXT@{self.username}@{message}\n"
           try:
               self.sock.sendall(data.encode())
           except:
               pass
       self.message_entry.delete(0, END)

   # 3 підключенння для отримання повідомлення
   def recv_message(self):
       buffer = ""
       while True:
           try:
               chunk = self.sock.recv(4096)
               if not chunk:
                   break
               buffer += chunk.decode('utf-8', errors='ignore')

               while "\n" in buffer:
                   line, buffer = buffer.split("\n", 1)
                   self.handle_line(line.strip())

           except:
               break
       self.sock.close()


    #4 підключення для відображення повідомлення
   def handle_line(self, line):
       if not line:
           return
       parts = line.split("@", 3)
       msg_type = parts[0]

       if msg_type == "TEXT":
           if len(parts) >= 3:
               author = parts[1]
               message = parts[2]
               self.add_message(f"{author}: {message}",anchor='e')
       elif msg_type == "IMAGE":
           if len(parts) >= 4:
               author = parts[1]
               filename = parts[2]
               b64_img = parts[3]
               try:
                   img_data = base64.b64decode(b64_img)
                   pil_img = Image.open(io.BytesIO(img_data))
                   ctk_img = CTkImage(pil_img, size=(300, 300))
                   self.add_message(f"{author} надіслав(ла) зображення: {filename}", img=ctk_img,anchor='e')
               except Exception as e:
                   self.add_message(f"Помилка відображення зображення: {e}",anchor='e')
       else:
           self.add_message(line)

   #4 підключення для відправки картинок
   def open_image(self):
       file_name = filedialog.askopenfilename()
       if not file_name:
           return
       try:
           with open(file_name, "rb") as f:
               raw = f.read()
           b64_data = base64.b64encode(raw).decode()
           short_name = os.path.basename(file_name)
           data = f"IMAGE@{self.username}@{short_name}@{b64_data}\n"
           self.sock.sendall(data.encode())
           self.add_message('', CTkImage(light_image=Image.open(file_name), size=(300, 300)),anchor='w')
       except Exception as e:
           self.add_message(f"Не вдалося надіслати зображення: {e}",anchor='w')
win = MainWindow()
win.mainloop()
