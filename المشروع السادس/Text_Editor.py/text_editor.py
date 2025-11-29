import tkinter as tk
from tkinter import filedialog
# كتابة وظائف الفتح, والحفظ
def open_file():
    file_Path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not file_Path:
        return
    txt_edit.delete(1.0, tk.END)
    with open(file_Path, "r") as input_file:
        text = input_file.read()
        txt_edit.insert(tk.END, text)
    window.title(f"Almdrasa Text Editor - {file_Path}")


def save_file():
    file_Path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not file_Path:
        return
    with open(file_Path, "w") as output_file:
        text = txt_edit.get(1.0, tk.END)
        output_file.write(text)
# انشاء نافذة
window = tk.Tk()
window.rowconfigure(0,minsize=800, weight =1)
window.columnconfigure(1,minsize=800, weight =1)
window.title("Almdrasa Text Editor")



# انشاء صندوق الكتابة
txt_edit =tk.Text(master = window, background="bisque")
txt_edit.grid(row= 0, column =1, sticky ="nsew")

# انشاء اطار للأزرار
frm_btns =tk.Frame(window, background="lightgray", width=100)
frm_btns.grid(row=0, column=0, sticky="nsew")
# انشاء أزرار
btn_open =tk.Button(master =frm_btns, relief ='raised',bd = 2, text= "Open", command= open_file  )
btn_open.grid(row =0, column=0,sticky="nsew")
btn_save =tk.Button(master =frm_btns, relief ='raised',bd = 2, text= "Save As..", command= save_file )
btn_save.grid(row =1, column=0,sticky="nsew")

window.mainloop()




