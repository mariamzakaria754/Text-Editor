# 📚 أولاً: ما الذي ستقوم به؟
# في هذا القسم، 
# ستقوم ببناء تطبيق بسيط باستخدام مكتبة Tkinter 
# (مكتبة لعمل الواجهات الرسومية GUI في بايثون).
# فكرة التطبيق:
# يدخل المستخدم درجة حرارة بالفهرنهايت (°F) في مربع نص.
# يضغط على زر.
# يقوم التطبيق بتحويل الدرجة إلى درجة مئوية (°C) ويعرضها على الشاشة.
# 📋 مكونات التطبيق التي ستحتاجها:
# التطبيق يتكوّن من 3 عناصر رئيسية:
# المكون	الغرض
# Entry (ent_temperature)	مكان لكتابة درجة الحرارة بالفهرنهايت.
# Label (lbl_result)	مكان لعرض نتيجة التحويل (درجة الحرارة بالمئوية).
# Button (btn_convert)	زر عند الضغط عليه يقوم بالتحويل وعرض النتيجة.
# 🔲 ترتيب العناصر في الواجهة
# سترتب العناصر باستخدام نظام الشبكة (Grid Layout):
# كل عنصر في عمود (Column) مختلف.
# كلها على صف واحد (Row واحد).
# لكن لكي تجعل الواجهة أكثر وضوحًا للمستخدم:
# بجانب مربع الكتابة (Entry) ستضع نصًا يظهر رمز الفهرنهايت (℉).
# زر التحويل (Button) سيكون عليه سهم أسود صغير ➔ (رمز Unicode).
# نتيجة التحويل ستكون مكتوبًا بجانبها رمز السيلسيوس (℃).
# 📋 كيف تكتب الرموز؟
# لكتابة رمز الفهرنهايت (℉):
# تكتب النص "\N{DEGREE FAHRENHEIT}"
# لكتابة السهم ➔:
# تكتب النص "\N{RIGHTWARDS BLACK ARROW}"
# لكتابة رمز السيلسيوس (℃):
# تكتب النص "\N{DEGREE CELSIUS}"
# باستخدام Unicode الذي تدعمه بايثون تلقائيًا.

# ✨ ملخص تخطيطي للواجهة:
# مكان	مكون
# العمود 0	مربع كتابة (Entry) لدرجة الفهرنهايت
# العمود 1	نص يظهر رمز ℉
# العمود 2	زر التحويل ➔
# العمود 3	نتيجة التحويل مع رمز ℃
# 🔥 ماذا ستفعل البرمجة؟
# بمجرد أن تكتب الكود:
# المستخدم يدخل قيمة (مثلاً: 100℉)
# يضغط على زر التحويل ➔
# البرنامج يحسب الدرجة المئوية بقانون التحويل:
# Celsius
# ثم يعرض النتيجة بجانب رمز ℃.
# ✅ إذن، خطوات العمل بالترتيب:
# استيراد مكتبة tkinter.
# إنشاء نافذة جديدة (window = tk.Tk()).
# إنشاء مكونات واجهة المستخدم الثلاثة: Entry + Label + Button.
# ترتيبهم داخل النافذة باستخدام .grid().
# ربط زر التحويل بوظيفة تقوم بحساب النتيجة وتحديث النص.
# تشغيل حلقة الأحداث window.mainloop().
# (_____________________________________________________________________________________________________)
import tkinter as tk
# انشاء دالة لتحويل درجة الحرارة بالفرنهات الى سليزيس
# الدالة وظيفتها: تحويل درجة الحرارة من فهرنهايت (°F) إلى سيلسيوس (°C).

def fahrenheit_to_celsius():
     
# """Convert the value for Fahrenheit to Celsius and insert the
                    # result into lbl_result.
# """
    fahrenheit = ent_temperature.get()
    celsius = (5 / 9) * (float(fahrenheit) - 32)#  لقانون لتحويل فهرنهايت إلى سيلسيوس
    lbl_result["text"] = f"{round(celsius, 2)} \N{DEGREE CELSIUS}"
# Set up the window
window = tk.Tk()
window.title("Temperature Converter")
window.resizable(width=False, height=False)

# Create the Fahrenheit entry frame with an Entry
# widget and label in it

frame_entry =tk.Frame(master = window)
ent_temperature = tk.Entry(master = frame_entry, width =10)
lbl_temp = tk.Label(master =frame_entry, text="\N{DEGREE FAHRENHEIT}")

# Layout the temperature Entry and Label in frm_entry
# using the .grid() geometry manager
ent_temperature.grid(row=0, column=0, sticky = "e")
lbl_temp.grid(row = 0, column = 1, sticky = "w")

# Create the conversion Button and result display Label
btn_converter =tk.Button(
   master= window,
   text = "\N{RIGHTWARDS BLACK ARROW}", 
   command =fahrenheit_to_celsius
                     )
lbl_result = tk.Label(master= window, text="\N{DEGREE CELSIUS}")

# Set up the layout using the .grid() geometry manager
frame_entry.grid(row=0, column=0, padx=10)
btn_converter.grid(row = 0, column = 2, padx =10 )
lbl_result.grid(row = 0, column = 3, padx =10 )
# Run the application
window.mainloop()

                
                           