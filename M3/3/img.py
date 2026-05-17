from PIL import Image
from customtkinter import *

image = Image.open("3.png")
#image.show()

print(image.size)
print(image.format)
print(image.mode)

window = CTk()
window.geometry("300x300")

ctk_image = CTkImage(image, size= (200,200))
label = CTkLabel(window, image=ctk_image,text="" )
label.pack()

btn = CTkButton(window, image=ctk_image, text="")
btn.pack()

window.mainloop()

