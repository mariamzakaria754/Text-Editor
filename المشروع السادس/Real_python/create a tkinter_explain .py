import tkinter as tk
window = tk.Tk()
# label = tk.Label(text= "Hello, Tkinter", foreground ="black", background ="white", width=20, height=5)
# label.pack()
# button = tk.Button(text= "click me", width=20, height=5, foreground ="yellow",background="blue")
# button.pack()
# window.mainloop()
# #### entryادخال نص باستخدام
# # entry = tk.Entry(foreground ="black",background ="white", width=25)
# # entry.get()
# # entry.delete(0, tk.END)
# # entry.insert(0,"Hello")
# # entry = tk.Entry(fg="yellow", bg="blue", width=50)
# # entry.get()  # لاسترجاع النص
# # entry.delete(0, tk.END)  # لحذف النص بالكامل
# # entry.insert(0, "Hello")  # لإدخال نص في البداية
# # import tkinter as tk
# # # # إنشاء نافذة رئيسية
# # # Create main window
# # window = tk.Tk()

# #### entryمثال ع
# # إنشاء واجهة إدخال
# # # Create Entry widget
# window = tk.Tk()
# entry = tk.Entry(fg="yellow", bg="green", width=50)
# entry.pack()  # Display the entry widget in the window
# # # دالة لاسترجاع النص المدخل
# # Function to retrieve text from the entry widget
# def get_text():
#     text = entry.get()
#     print(f"Entered text is: {text}")
# # # دالة لحذف النص المدخل
# # Function to delete the text from the entry widget
# def delete_text():
#     entry.delete(0, tk.END)
#     print("Text deleted")
# # دالة لإدخال نص جديد
# # Function to insert new text into the entry widget
# def insert_text():
#     entry.insert(0, "Hello")
#     print("Inserted text 'Hello'")
# # # # إنشاء أزرار لتنفيذ الدوال
# # # # Create buttons to perform the operations
# button_get = tk.Button(text="Get Text", command=get_text)
# button_get.pack()
# button_delete = tk.Button(text="Delete Text", command=delete_text)
# button_delete.pack()
# button_insert = tk.Button(text="Insert Text", command=insert_text)
# button_insert.pack()
# window.mainloop()
# # # # تشغيل نافذة Tkinter
# # # Run the Tkinter window
# ####  Text()انشاء نص متعدد الأسطر
# # #
# text_box = tk.Text()
# text_box.get("1.0", "1.5")
# text_box.delete("1.0", "1.5")
# text_box.insert(tk.END, "newline")
# text_box.pack()
# window.mainloop()
# # import tkinter as tk

# ### مثال Text()
# # # إنشاء نافذة جديدة
# # window = tk.Tk()

# # # إنشاء ويدجت Text
# text_box = tk.Text(window, height=5, width=40)
# text_box.pack()

# # إدخال نص في ويدجت Text
# text_box.insert(tk.END, "Hello, this is the first line.\n")
# text_box.insert(tk.END, "And here is the second line.\n")

# # زر لاسترجاع النص
# def retrieve_text():
#     # استرجاع النص من السطر الأول حتى السطر الثاني
#     text = text_box.get("1.0", tk.END)
#     print("Retrieved text:")
#     print(text)

# # زر لحذف النص
# def delete_text():
#     # حذف النص من السطر الأول حتى السطر الثاني
#     text_box.delete("1.0", "2.0")

# # زر لإدخال نص جديد
# def insert_new_text():
#     # إدخال نص جديد في السطر الثالث
#     text_box.insert(tk.END, "This is a new line added to the Text widget.\n")

# # إضافة الأزرار للنافذة
# retrieve_button = tk.Button(window, text="Retrieve Text", command=retrieve_text)
# retrieve_button.pack()

# delete_button = tk.Button(window, text="Delete Text", command=delete_text)
# delete_button.pack()

# insert_button = tk.Button(window, text="Insert New Line", command=insert_new_text)
# insert_button.pack()

# # تشغيل نافذة Tkinter
# window.mainloop()

# ### انشاء frame

# # انشاء فريمين
# frame_a =tk.Frame()
# frame_b =tk.Frame()

# # اضافة ليبل لكل فريم
# label_a= tk.Label(master=frame_a, text= "I'm in a frame_A" )
# label_a.pack()# تعبئة الليبل في الفريم الأول

# label_b= tk.Label(master=frame_b, text= "I'm in a frame_B" )
# label_b.pack()# تعبئة الليبل في الفريم الثاني

# # اضافة الفريمات الى النافذة
# frame_a.pack()# تعبئة الفريم الأول في النافذة
# frame_b.pack()# تعبئة الفريم الثاني الى النافذة
# window.mainloop()

# ### reliefتعيين حدوداطار باستخدام 
# #  هذا الكود، نستخدم مكتبة  لإنشاء نافذة تحتوي على خمسة إطارات Tkinter
# # (Frames)، وكل إطار لديه تأثير حدود مختلف. التأثيرات هي:

# # مسطح (flat): لا يوجد حدود.
# # غائر (sunken): الإطار يبدو كأنه غارق داخل النافذة.
# # مرتفع (raised): الإطار يبدو وكأنه مرتفع عن النافذة.
# # مغروز (groove): الإطار يبدو وكأنه يحتوي على أخدود حوله.
# # مشدود (ridge): الإطار يبدو وكأنه يحتوي على حافة مرتفعة حوله.

# #  تخزين تأثيرات الحدود في متغير يسمى(تأثيرات الحدود)
# border_effects ={

#      "flat": tk.FLAT,
#     "sunken": tk.SUNKEN,
#     "raised": tk.RAISED,
#     "groove": tk.GROOVE,
#     "ridge": tk.RIDGE,
# }
# window = tk.Tk()
# # شرح الكود خطوة بخطوة:
# # تعريف التأثيرات: في بداية الكود، نعرف قاموس border_effects الذي يحتوي على أسماء التأثيرات والقيم الخاصة بها مثل tk.FLAT, tk.SUNKEN, وهكذا.
# # إنشاء نافذة: نبدأ بإنشاء نافذة باستخدام tk.Tk().
# # حلقة for: نقوم بتكرار هذا القاموس باستخدام حلقة for لكي ننشئ إطارًا لكل تأثير من التأثيرات.
# # إنشاء الإطارات: داخل الحلقة، نقوم بإنشاء إطار باستخدام tk.Frame(). نحدد لكل إطار تأثير الحدود (الـ relief) وعرض الحد (الـ borderwidth).
# # إضافة تسمية: داخل كل إطار، نضع تسمية (Label) تحتوي على اسم التأثير لكي نعرف أي تأثير ينتمي إلى أي إطار.
# # ترتيب الإطارات: نستخدم frame.pack(side=tk.LEFT) لترتيب الإطارات أفقياً داخل النافذة.
# # في النهاية، ستظهر نافذة تحتوي على خمسة إطارات مع تأثيرات مختلفة حولها.

# #for relief_name, relief in ...:
# # هذه عبارة عن حلقة for تقوم بتكرار كل زوج (اسم التأثير و القيمة) في القاموس.
# # في كل مرة تمر فيها الحلقة:
# # relief_name يأخذ اسم التأثير (مثل "flat").
# # relief يأخذ القيمة المقابلة لهذا الاسم (مثل tk.FLAT).
# #لماذا نستخدم هذا؟نستخدم items() 
# # لكي نتمكن من الوصول إلى كل من الاسم والقيمة معًا في كل مرة تمر فيها الحلقة
# # ، مما يسهل التعامل مع القيم (التأثيرات) في الكود.

# for relief_name, relief in border_effects.items():

#     frame = tk.Frame (master = window, relief = relief, borderwidth = 5)
#     frame.pack(side= tk.LEFT)# تحديد مكان العنصر

#     label =tk.Label (master = frame, text = relief_name)
#     label.pack()


# window.mainloop()
#### مثال على التحكم بالتصميم باستخدام مدير التخطيط
# import tkinter as tk

# window = tk.Tk()

# # الإطار الأول
# frame1 = tk.Frame(master=window, bg="red", width=200, height=200)
# frame1.pack()

# # الإطار الثاني
# frame2 = tk.Frame(master=window, bg="blue", width=200, height=200)
# frame2.pack()

# # # عنصر داخل frame1
# # label1 = tk.Label(master=frame1, text="أنا داخل Frame1")
# # label1.grid(row=0, column=0)

# # # عنصر داخل frame2
# # label2 = tk.Label(master=frame2, text="أنا داخل Frame2")
# # label2.place(x=50, y=50)

# # window.mainloop()
# import tkinter as tk

# window = tk.Tk()

# frame1 = tk.Frame(master=window, width=100, height=100, bg="red")
# frame1.pack()

# frame2 = tk.Frame(master=window, width=50, height=50, bg="yellow")
# frame2.pack()

# frame3 = tk.Frame(master=window, width=25, height=25, bg="blue")
# frame3.pack()

# window.mainloop()
# ### pack()أمثلة على ال 
# #   - تابع للنافذة (`master=window`).
# # - بعدها استخدمنا `pack()` مع `fill=tk.X`:
# #   - يعني: **امدد الإطار عرضيًا** ليغطي كل عرض النافذة
# # # X معناها أملأ اللون افقيا
# import tkinter as tk
# window = tk.Tk()
# frame1 = tk.Frame(master=window, height=100, bg="red")
# frame1.pack(fill=tk.X)

# frame2 = tk.Frame(master=window, height=50, bg="yellow")
# frame2.pack(fill=tk.X)

# frame3 = tk.Frame(master=window, height=25, bg="blue")
# frame3.pack(fill=tk.X)
# window.mainloop()
# # #(__________________________________________________________________________________)
# import tkinter as tk
# window = tk.Tk()
# # Yمعناها املأ اللون رأسيا
# frame1 = tk.Frame(master=window, width=200, height=100, bg="red")
# frame1.pack(fill=tk.Y, side=tk.LEFT)

# frame2 = tk.Frame(master=window, width=100, bg="yellow")
# frame2.pack(fill=tk.Y, side=tk.LEFT)

# frame3 = tk.Frame(master=window, width=50, bg="blue")
# frame3.pack(fill=tk.Y, side=tk.LEFT)
# window.mainloop()
# # - `pack(fill=tk.BOTH, side=tk.LEFT, expand=True)` يعني:
# #   - ضع الإطار على **الجانب الأيسر** (`side=tk.LEFT`).
# #   - **املأه عرضيًا وعموديًا** (`fill=tk.BOTH`).
# #   - واسمح له أن **يتوسع** إذا كبرت النافذة (`expand=True`).
# import tkinter as tk

# window = tk.Tk()

# frame1 = tk.Frame(master=window, width=200, height=100, bg="red")
# frame1.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

# frame2 = tk.Frame(master=window, width=100, bg="yellow")
# frame2.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

# frame3 = tk.Frame(master=window, width=50, bg="blue")
# frame3.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

# window.mainloop()
# ###  ⭐place() أمثلة على 


# import tkinter as tk

# window = tk.Tk()

# frame = tk.Frame(master=window, width=150, height=150)
# frame.pack()

# label1 = tk.Label(master=frame, text="I'm at (0, 0)", bg="red")
# label1.place(x=0, y=0)

# label2 = tk.Label(master=frame, text="I'm at (75, 75)", bg="yellow")
# label2.place(x=75, y=75)

# window.mainloop()
# ###  ⭐grid() أمثلة على 
# # يقوم هذا الكود بإنشاء نافذة تحتوي على شبكة 3 × 3 من العناصر (Frame) كل منها يحتوي على تسمية (Label) تعرض "الصف" و "العمود" في الشبكة.

# # كل عنصر (إطار) يتم تحديده باستخدام .grid()، بينما التسمية داخل كل إطار يتم تحديدها باستخدام .pack().
# import tkinter as tk

# window = tk.Tk()  # إنشاء نافذة رئيسية من Tkinter

# # استخدام حلقتين لتكرار عملية إضافة الإطارات والعلامات
# for i in range(2):  # حلقة لتكرار الصفوف
#     for j in range(2):  # حلقة لتكرار الأعمدة
#         # إنشاء إطار (Frame) جديد داخل النافذة
#         frame = tk.Frame(master=window, relief=tk.RAISED, borderwidth=1)
#         frame.grid(row=i, column=j)  # وضع الإطار في الشبكة عند الصف i والعمود j

#         # إنشاء علامة (Label) داخل الإطار مع نص يوضح مكانها (الصف والعمود)
#         label = tk.Label(master=frame, text=f"Row {i}\nColumn {j}")
#         label.pack()  # وضع العلامة داخل الإطار باستخدام pack()

# window.mainloop()  # بدء الحلقة الرئيسية للنافذة
# #(_________________________________________________________________________________)
# import tkinter as tk

# window = tk.Tk()  # إنشاء نافذة رئيسية باستخدام مكتبة Tkinter

# # حلقتين لتكرار الإطارات في شبكة 3x3
# for i in range(3):  # حلقة تكرار الصفوف
#     for j in range(3):  # حلقة تكرار الأعمدة
#         # إنشاء إطار (Frame) داخل النافذة
#         frame = tk.Frame(
#             master=window,  # تحديد النافذة كـ "أب" (الـ master)
#             relief=tk.RAISED,  # إضافة تأثير الحدود المرفوعة (Raised)
#             borderwidth=1  # تحديد سمك الحدود للإطار
#         )
#         # استخدام .grid لوضع الإطار في موقع معين في الشبكة
#         # padx و pady هما قيمة padding (مسافة فارغة) بين الإطار والأعمدة أو الصفوف
#         frame.grid(row=i, column=j, padx=5, pady=5)

#         # إنشاء علامة (Label) داخل الإطار مع نص يوضح الصف والعمود
#         label = tk.Label(master=frame, text=f"Row {i}\nColumn {j}")
#         # وضع العلامة داخل الإطار باستخدام .pack()
#         label.pack()

# window.mainloop()  # بدء الحلقة الرئيسية لتشغيل نافذة Tkinter
# #(_________________________________________________________________________________________)
# # هذا السطر يحدد أن كل عمود وصف يجب أن يكون مرنًا عند تغيير حجم النافذة (عندما يكون weight=1).
# import tkinter as tk

# window = tk.Tk()

# # تحديد مرونة الأعمدة والصفوف عند تغيير حجم النافذة
# for i in range(3):
#     window.columnconfigure(i, weight=1, minsize=75)  # لكل عمود
#     window.rowconfigure(i, weight=1, minsize=50)  # لكل صف

#     for j in range(3):
#         frame = tk.Frame(
#             master=window,
#             relief=tk.RAISED,
#             borderwidth=1
#         )
#         frame.grid(row=i, column=j, padx=5, pady=5)
#         label = tk.Label(master=frame, text=f"Row {i}\nColumn {j}")
#         label.pack(padx=5, pady=5)

# window.mainloop()
#(___________________________________________________________________________________________)
# ### Sticky المرونة في تغيير المكان داخل الخلايا باستخدام 
# import tkinter as tk

# window = tk.Tk()
# window.columnconfigure(0, minsize=250)
# window.rowconfigure([0, 1], minsize=100)

# label1 = tk.Label(text="A")
# label1.grid(row=0, column=0)

# label2 = tk.Label(text="B")
# label2.grid(row=1, column=0)

# window.mainloop()

# #(_____________________________________________________________________________________________)
# import tkinter as tk

# window = tk.Tk()
# window.columnconfigure(0, minsize=250)
# window.rowconfigure([0, 1], minsize=100)

# label1 = tk.Label(text="A")
# label1.grid(row=0, column=0, sticky="n")

# label2 = tk.Label(text="B")
# label2.grid(row=1, column=0, sticky="n")

# window.mainloop()
# #(______________________________________________________________________________________________)
# import tkinter as tk

# window = tk.Tk()
# window.columnconfigure(0, minsize=250)
# window.rowconfigure([0, 1], minsize=100)

# label1 = tk.Label(text="A")
# label1.grid(row=0, column=0, sticky="ne")

# label2 = tk.Label(text="B")
# label2.grid(row=1, column=0, sticky="sw")

# window.mainloop()
# #(______________________________________________________________________________________)
# import tkinter as tk

# window = tk.Tk()

# window.rowconfigure(0, minsize=50)
# window.columnconfigure([0, 1, 2, 3], minsize=50)

# label1 = tk.Label(text="1", bg="black", fg="white")
# label2 = tk.Label(text="2", bg="black", fg="white")
# label3 = tk.Label(text="3", bg="black", fg="white")
# label4 = tk.Label(text="4", bg="black", fg="white")

# label1.grid(row=0, column=0)
# label2.grid(row=0, column=1, sticky="ew")
# label3.grid(row=0, column=2, sticky="ns")
# label4.grid(row=0, column=3, sticky="nsew")

# window.mainloop()

#### التعامل مع الاحداث ومعالجات الاحداث
# events = []

# Create an event handler
# import tkinter as tk

# window = tk.Tk()

# def handle_keypress(event):
#     """Print the character associated to the key pressed"""
#     print(event.char)

# while True:
#     if events == []:
#         continue

#     event = events[0]

#     # If event is a keypress event object
#     if event.type == "keypress":
#         # Call the keypress event handler
#         handle_keypress(event)

#(__________________________________________________________________________________________)
# # عند الضغط علىاي مفتاح
# import tkinter as tk

# window = tk.Tk()

# def handle_keypress(event):
#     """Print the character associated to the key pressed"""
#     print(event.char)
# # Bind keypress event to handle_keypress()
# window.bind("<Key>", handle_keypress)
# window.mainloop()
# # عند الضغط على زر
# def handle_click(event):
#     print("The button was clicked!")

# button = tk.Button(text="Click me!")
# button.bind("<Button-1>", handle_click)


# ####باستخدام COMMAND

# import tkinter as tk
# window = tk.Tk()
# # التخطيط داخل النافذة
# window.rowconfigure(0, minsize = 50, weight = 1)
# window.columnconfigure([0,1,2], minsize = 50, weight = 1)
# # انشاء الازرار والأرقام
# btn_decrease=tk.Button(master = window, text= "-")
# btn_decrease.grid(row = 0, column = 0, sticky = "nsew"  )

# lbl_value =tk.Label(master = window, text = "0")
# lbl_value.grid(row = 0, column = 1 )

# btn_increase=tk.Button(master = window, text= "+")
# btn_increase.grid(row = 0, column = 2, sticky = "nsew"  )
# window.mainloop()
# # الأزرار لا تفعل شيئا عند الضغط عليها 
# # نحتاج الى كتابة وظيفتين:
# # increase(): تقرأ الرقم الحالي ➔ تزيده واحد ➔ تحدث النص.
# # decrease(): تقرأ الرقم الحالي ➔ تنقصه واحد ➔ تحدث النص.
# def increase():
#     value =int(lbl_value["text"] )
#     lbl_value["text"] = f"{value + 1}"

# def decrease():
#     value =int(lbl_value["text"] )
#     lbl_value["text"] = f"{value - 1}"   

# def increase():
#  value =int(lbl_value["text"] )
#  lbl_value["text"] = f"{value + 1}"

# # كيف نربط الزر مع الدالة
# #  داخل الزر ونقول له يا زر لما يتم الضغط عليك شغل هذه الدالةcommandنستخدم خاصية اسمها 
# btn_decrease=tk.Button(master = window, text= "-", command = decrease )
# btn_increase=tk.Button(master = window, text= "+", command = increase)
# (__________________________________________________________________________________________)
# # الكود النهائي لما سبق
# import tkinter as tk

def increase():
    value = int(lbl_value["text"])
    lbl_value["text"] = f"{value + 1}"

def decrease():
    value = int(lbl_value["text"])
    lbl_value["text"] = f"{value - 1}"

window = tk.Tk()

window.rowconfigure(0, minsize=50, weight=1)
window.columnconfigure([0, 1, 2], minsize=50, weight=1)

btn_decrease = tk.Button(master=window, text="-", command=decrease)
btn_decrease.grid(row=0, column=0, sticky="nsew")

lbl_value = tk.Label(master=window, text="0")
lbl_value.grid(row=0, column=1)

btn_increase = tk.Button(master=window, text="+", command=increase)
btn_increase.grid(row=0, column=2, sticky="nsew")

window.mainloop()
