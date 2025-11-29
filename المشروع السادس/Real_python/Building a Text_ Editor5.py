# في هذا المثال، سنقوم ببناء تطبيق محرر نصوص باستخدام مكتبة Tkinter.
#  سنقوم بإنشاء تطبيق يحتوي على وظائف لفتح الملفات النصية، تحريرها، وحفظها.
#  هذه الوظائف تتطلب ثلاثة مكونات رئيسية في واجهة المستخدم:

# زر لفتح الملف (btn_open).
# زر لحفظ الملف (btn_save).
# مربع نص لتحرير النصوص (txt_edit).
# خطوات بناء التطبيق:
# 1. التخطيط العام للتطبيق:
# سيكون لديك زر فتح و زر حفظ على الجانب الأيسر من النافذة.
# مربع النص (TextBox) الذي سيحمل النصوص التي ستقوم بكتابتها وتحريرها سيكون على الجانب الأيمن.
# النافذة نفسها سيكون لها ارتفاع 800 بكسل كحد أدنى،
#  بينما سيكون مربع النص ذو عرض 800 بكسل كحد أدنى.
# عند تغيير حجم النافذة، سيقوم مربع النص بتغيير حجمه ليتناسب مع الحجم الجديد،
#  ولكن الأزرار ستظل ثابتة في عرضها.
# 2. التصميم باستخدام .grid():
# ستستخدم مدير التخطيط grid لضبط شكل وتوزيع العناصر داخل نافذة التطبيق.
# النافذة تحتوي على صف واحد وعمودين:
# العمود الأول يحتوي على الأزرار ويكون ضيقًا.
# العمود الثاني يحتوي على مربع النص ويكون عريضًا.
# 3. إعداد الحد الأدنى للأحجام:
# سيتم ضبط الحد الأدنى لحجم النافذة و مربع النص باستخدام 
# .rowconfigure() و .columnconfigure() بحيث يتم تحديد الحد الأدنى (minsize) عند 800 بكسل.
# ستقوم بتحديد الوزن (weight)
#  لهذه الأعمدة والصفوف إلى 1 لضمان أن العناصر تتكيف مع تغيير حجم النافذة.
# 4. إضافة إطار للأزرار:
# لكي يكون لديك الأزرار في نفس العمود ولكن مكدسة رأسياً (واحدة فوق الأخرى)، ستقوم بإنشاء إطار (Frame) يسمى frm_buttons. داخل هذا الإطار، سيتم وضع الأزرار btn_open و btn_save.
# 5. التصميم:
# يتم ترتيب الأزرار داخل الإطار باستخدام grid() أو pack()
# ، ولكن في هذا المثال، سنستخدم grid() لأنه أسهل في التعامل مع توزيع الأزرار.
# سيتم وضع الأزرار داخل العمود الأول من الشبكة (Grid)
# ، بينما سيكون مربع النص في العمود الثاني.
import tkinter as tk
from  tkinter import filedialog


# كتابة وظائف الفتح, والحفظ
# دالة الكتابة
def open_file():
    file_path = filedialog.askopenfilename(filetypes = [("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return
    txt_edit.delete(1.0, tk.END)
    with open(file_path, "r") as input_file:
        text= input_file.read()
        txt_edit.insert(tk.END, text)
# دالة الحفظ
def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension = ".txt",
     filetypes= [("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return
    with open(file_path, "w") as output_file:
        text = txt_edit.get(1.0, tk.END)
        output_file.write(text)


#  انشاء نافذة رئيسية
window = tk.Tk()
window.title("Simple Text Editor")
window.rowconfigure(0, minsize=800, weight = 1)
window.columnconfigure(1, minsize=800, weight = 1)
 # صندوق كتابة النصوص
txt_edit =tk.Text(window)
txt_edit.grid(row = 0, column = 1, sticky = "nsew")

## انشاء مكونات التطبيق
# اطار للأزرار
frm_buttons = tk.Frame(master = window, relief= tk.RAISED, bd = 2)
frm_buttons.grid(row = 0, column =0, sticky = "ns")

# انشاء الأزرار
btn_open = tk.Button(master = frm_buttons, text= "Open", command = open_file )
btn_save =  tk.Button(master = frm_buttons, text= "Save As...", command = save_file )

btn_open.grid(row = 0, column=0, pady=5, padx=5 )
btn_save.grid(row = 1, column=0, pady=5, padx=5 )

# تشغيل البرنامج
window.mainloop()



