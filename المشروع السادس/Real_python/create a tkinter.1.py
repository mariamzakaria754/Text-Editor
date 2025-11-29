import tkinter as tk
window = tk.Tk()
label = tk.Label(text= "Hello, Tkinter", foreground ="black", background ="white", width=10, height=2)
label.pack()
button = tk.Button(text= "click me", width=25, height=5, foreground ="yellow",background="blue")
button.pack()
window.mainloop()