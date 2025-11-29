# import tkinter as tk
# from tkinter import filedialog, messagebox

# def open_file():
#     """
#     تفتح هذه الدالة نافذة لاختيار ملف نصي ثم تقرأ محتواه وتعرضه داخل مربع النص.
#     في حال حدوث خطأ، يظهر تنبيه للمستخدم.
#     """
#     file_path = filedialog.askopenfilename(
#         filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
#     )
#     if not file_path:
#         return  # المستخدم لم يختر أي ملف

#     try:
#         with open(file_path, "r", encoding="utf-8") as input_file:
#             text = input_file.read()
#             txt_edit.delete("1.0", tk.END)  # حذف النص الحالي
#             txt_edit.insert(tk.END, text)   # إدراج النص الجديد
#         window.title(f"Almdrasa Text Editor - {file_path}")
#         messagebox.showinfo("File Opened", "تم فتح الملف بنجاح.")
#     except Exception as e:
#         messagebox.showerror("Error", f"حدث خطأ أثناء فتح الملف:\n{e}")

# def save_file():
#     """
#     تفتح هذه الدالة نافذة لحفظ محتوى مربع النص في ملف نصي.
#     في حال حدوث خطأ أثناء الحفظ، يتم تنبيه المستخدم.
#     """
#     file_path = filedialog.asksaveasfilename(
#         defaultextension=".txt",
#         filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
#     )
#     if not file_path:
#         return  # المستخدم ألغى الحفظ

#     try:
#         text = txt_edit.get("1.0", tk.END)
#         with open(file_path, "w", encoding="utf-8") as output_file:
#             output_file.write(text.strip())
#         messagebox.showinfo("File Saved", "تم حفظ الملف بنجاح.")
#     except Exception as e:
#         messagebox.showerror("Error", f"حدث خطأ أثناء حفظ الملف:\n{e}")

# # إعداد نافذة البرنامج
# window = tk.Tk()
# window.title("Almdrasa Text Editor")
# window.geometry("900x600")
# window.rowconfigure(0, weight=1)
# window.columnconfigure(1, weight=1)

# # إنشاء مربع النص الأساسي
# txt_edit = tk.Text(window, background="ivory", font=("Arial", 12))
# txt_edit.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

# # إطار جانبي يحتوي على الأزرار
# frm_btns = tk.Frame(window, background="#dcdcdc", width=100)
# frm_btns.grid(row=0, column=0, sticky="ns")

# # زر لفتح الملفات
# btn_open = tk.Button(frm_btns, text="Open", command=open_file, bg="#f0f0f0", relief="raised")
# btn_open.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

# # زر لحفظ الملفات
# btn_save = tk.Button(frm_btns, text="Save As..", command=save_file, bg="#f0f0f0", relief="raised")
# btn_save.grid(row=1, column=0, sticky="ew", padx=10, pady=10)

# # بدء تشغيل واجهة البرنامج
# window.mainloop()
#________________________________________________________________________________________

import tkinter as tk
from tkinter import filedialog, messagebox

def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not file_path:
        return

    try:
        with open(file_path, "r", encoding="utf-8") as input_file:
            text = input_file.read()
            txt_edit.delete(1.0, tk.END)
            txt_edit.insert(tk.END, text)
        window.title(f"Almdrasa Text Editor - {file_path}")
        messagebox.showinfo("File Opened", "File opened successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open file:\n{e}")

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not file_path:
        return

    try:
        text = txt_edit.get(1.0, tk.END)
        with open(file_path, "w", encoding="utf-8") as output_file:
            output_file.write(text.strip())
        messagebox.showinfo("File Saved", "File saved successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file:\n{e}")

# إنشاء نافذة البرنامج
window = tk.Tk()
window.title("Almdrasa Text Editor")
window.geometry("900x600")

# منطقة النص
txt_edit = tk.Text(window, background="ivory", font=("Arial", 12))
txt_edit.pack(side="right", fill="both", expand=True, padx=5, pady=5)

# الإطار الجانبي للأزرار
frm_btns = tk.Frame(window, background="#dcdcdc", width=100)
frm_btns.pack(side="left", fill="y", padx=10, pady=10)

# زر الفتح
btn_open = tk.Button(frm_btns, text="Open", command=open_file, bg="#f0f0f0", relief="raised")
btn_open.pack(fill="x", padx=10, pady=10)

# زر الحفظ
btn_save = tk.Button(frm_btns, text="Save As..", command=save_file, bg="#f0f0f0", relief="raised")
btn_save.pack(fill="x", padx=10, pady=10)

window.mainloop()

# txt_edit(منطقة النص):

# استخدمنا pack(side="right", fill="both", expand=True)لتوسيع منطقة النافذة لشغل المساحة المتبقية من.

# frm_btns(إطلاق النار):

# استخدمنا pack(side="left", fill="y")لتوزيع الأزرار في العمود الجانبي بشكل عمودي (يسار).

# الأزرار (فتح حفظ):

# لقد قمنا pack(fill="x")بتشكيل الأزرار لتمتد بشكل عرضي لتغطي كامل المساحة المتاحة في العمود الجانبي.

# الفرق بين packو grid:
# pack: يوزع العناصر عموديًا أو أفقيًا. يمكن sideاستخدامه مع fillو و و expandتوزيع العناصر.

# place: يتيح لك تحديد موقع الويب فعليًا باستخدام التأثيرات (x, y)، ولكن في هذا الكود لا يستخدم placeلأنه أقل توزيعًا للأزرار.