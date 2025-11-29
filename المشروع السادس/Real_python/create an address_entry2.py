# # المعطيات
# # Below is an image of an address entry form made with Tkinter:
# # An address entry form window built with Tkinter
# # Write a complete script that re-creates the window. You may use any geometry manager you like.
# # المطلوب
# # create an Address Entry form?
# # الحل
# import tkinter as tk
# window = tk.Tk()
# window.title( " Address Entry form ")

# # frameانشاء اطار او 
# frame = tk.Frame(master=window, relief= tk.GROOVE, borderwidth=5,  width=500, height=100)
# frame.grid()


# #  "First Name:"
# lbl_name1 =tk.Label(master= frame, text = "First Name:" )
# lbl_name1.grid(row=0, column=0, sticky ="E")
# ent_name1 =tk.Entry(master = frame, fg ="black", bg ="white", width =50)
# ent_name1.grid(row=0, column=1)
# # "Last Name:"
# lbl_name2 =tk.Label(master= frame, text = "Last Name:" )
# lbl_name2.grid(row=1, column=0, sticky ="E")
# ent_name2 =tk.Entry(master = frame, fg ="black", bg ="white", width =50)
# ent_name2.grid(row=1, column=1)
# # "Address Line 1:"
# lbl_address1 =tk.Label(master = frame, text = "Address Line 1:" )
# lbl_address1.grid(row=2, column=0, sticky ="E")
# ent_address1=tk.Entry(master = frame, fg ="black", bg ="white", width =50)
# ent_address1.grid(row=2, column=1)
# # "Address Line 2:"
# lbl_address2 =tk.Label(master = frame, text = "Address Line 2:" )
# lbl_address2.grid(row=3, column=0, sticky ="E")
# ent_address2=tk.Entry(master = frame, fg ="black", bg ="white", width =50)
# ent_address2.grid(row=3, column=1)
# # "City:"
# lbl_city =tk.Label(master = frame, text = "City:")
# lbl_city.grid(row=4, column=0, sticky ="E" )
# ent_city=tk.Entry(master = frame, fg="black", bg ="white", width =50)
# ent_city.grid(row=4, column=1)
# # "Stat/Province:"
# lbl_state =tk.Label(master = frame, text = "Stat/Province:")
# lbl_state.grid(row=5, column=0, sticky ="E" )
# ent_state=tk.Entry(master = frame, fg ="black", bg ="white", width =50)
# ent_state.grid(row=5, column=1)

# # "Postal Code:"
# lbl_code =tk.Label(master = frame, text = "Postal Code:")
# lbl_code .grid(row= 6, column=0, sticky ="E" )
# ent_code =tk.Entry(master = frame, fg ="black", bg ="white", width =50)
# ent_code .grid(row= 6, column=1)
# # "Country:"
# lbl_country =tk.Label(master = frame, text = "Country:")
# lbl_country.grid(row= 7, column=0, sticky ="E" )
# ent_country =tk.Entry(master = frame, fg ="black", bg ="white", width =50)
# ent_country .grid(row= 7, column=1)

# # Button
# btn_clear = tk.Button(master= frame, text= "Clear",width=10, fg ="black", bg ="white")
# btn_clear.grid(row=8, column=1, padx=20, pady=10, sticky="e")

# btn_submit = tk.Button(master= frame, text= "Submit",width=10, fg ="black",bg ="white")
# btn_submit.grid(row=8, column=2, padx=20, pady=10, sticky="w")

# window.mainloop()

import tkinter as tk
### حل التمرين باستخدام الشات جي بي تي
# إعداد نافذة التطبيق
window = tk.Tk()
window.title("Address Entry Form")

# إنشاء إطار يحتوي على كل المدخلات
frame = tk.Frame(master=window, relief=tk.GROOVE, borderwidth=5, padx=10, pady=10)
frame.grid(padx=10, pady=10)

# قائمة تحتوي على أسماء الحقول مع النصوص المرفقة بها
fields = [
    ("First Name:", 0),
    ("Last Name:", 1),
    ("Address Line 1:", 2),
    ("Address Line 2:", 3),
    ("City:", 4),
    ("State/Province:", 5),
    ("Postal Code:", 6),
    ("Country:", 7),
]

# قاموس لتخزين المدخلات
entries = {}

# إنشاء الحقول من خلال قائمة الحقول
for label_text, row in fields:
    label = tk.Label(master=frame, text=label_text)
    label.grid(row=row, column=0, sticky="e", pady=5)
    entry = tk.Entry(master=frame, fg="black", bg="white", width=50)
    entry.grid(row=row, column=1, pady=5)
    entries[label_text] = entry  # تخزين المدخل في القاموس

# وظائف الأزرار
def clear_entries():
    """مسح كافة المدخلات."""
    for entry in entries.values():
        entry.delete(0, tk.END)

def submit_entries():
    """عرض المدخلات في وحدة التحكم."""
    data = {label: entry.get() for label, entry in entries.items()}
    print("Submitted Data:")
    for field, value in data.items():
        print(f"{field} {value}")

# زر "Clear"
btn_clear = tk.Button(master=frame, text="Clear", width=10, fg="black", bg="white", command=clear_entries)
btn_clear.grid(row=8, column=1, padx=20, pady=10, sticky="e")

# زر "Submit"
btn_submit = tk.Button(master=frame, text="Submit", width=10, fg="black", bg="white", command=submit_entries)
btn_submit.grid(row=8, column=2, padx=20, pady=10, sticky="w")

# تشغيل التطبيق
window.mainloop()
# باختصار:
# الدالة تقرأ كل البيانات من الفورم.
# تحطها في قاموس مرتب.
# تطبع البيانات في الكونسول.


# ببساطة:
# entries = الحقول + صناديق الإدخال الفارغة أو المملوءة.
# data = الحقول + النصوص المدخلة.

### حل الموقع
import tkinter as tk

# Create a new window with the title "Address Entry Form"
window = tk.Tk()
window.title("Address Entry Form")

# Create a new frame `frm_form` to contain the Label
# and Entry widgets for entering address information
frm_form = tk.Frame(relief=tk.SUNKEN, borderwidth=3)
# Pack the frame into the window
frm_form.pack()

# List of field labels
labels = [
    "First Name:",
    "Last Name:",
    "Address Line 1:",
    "Address Line 2:",
    "City:",
    "State/Province:",
    "Postal Code:",
    "Country:",
]

# Loop over the list of field labels
for idx, text in enumerate(labels):
    # Create a Label widget with the text from the labels list
    label = tk.Label(master=frm_form, text=text)
    # Create an Entry widget
    entry = tk.Entry(master=frm_form, width=50)
    # Use the grid geometry manager to place the Label and
    # Entry widgets in the row whose index is idx
    label.grid(row=idx, column=0, sticky="e")
    entry.grid(row=idx, column=1)

# Create a new frame `frm_buttons` to contain the
# Submit and Clear buttons. This frame fills the
# whole window in the horizontal direction and has
# 5 pixels of horizontal and vertical padding.
frm_buttons = tk.Frame()
frm_buttons.pack(fill=tk.X, ipadx=5, ipady=5)

# Create the "Submit" button and pack it to the
# right side of `frm_buttons`
btn_submit = tk.Button(master=frm_buttons, text="Submit")
btn_submit.pack(side=tk.RIGHT, padx=10, ipadx=10)

# Create the "Clear" button and pack it to the
# right side of `frm_buttons`
btn_clear = tk.Button(master=frm_buttons, text="Clear")
btn_clear.pack(side=tk.RIGHT, ipadx=10)

# Start the application
window.mainloop()