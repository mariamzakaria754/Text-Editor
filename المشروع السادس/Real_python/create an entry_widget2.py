# العنوان 
# Exercise: Create an Entery Widget and insert some text?

# المطلوب
# Write a complete script that displays an Entry widget that’s 40 text units wide and
#  has a white background and black text. Use .insert() 
# to display text in the widget that reads What is your name?.
import tkinter as tk
window = tk.Tk()
entry = tk.Entry(foreground = "black",background = "white", width = 40)
entry.insert(0,"What is your name?")
entry.pack()
window.mainloop()

