# تحقق من فهمك:
# التحدي:
# اكتب برنامجًا يحاكي رمي حجر نرد سداسي الأوجه.
# يجب أن يحتوي البرنامج على زر واحد عليه النص "Roll" (رمي).
# عندما ينقر المستخدم على الزر، يجب أن يتم عرض عدد عشوائي بين 1 و 6.
# ملاحظة:
# يمكنك توليد رقم عشوائي باستخدام الدالة randint() من مكتبة random في بايثون.
# إذا لم تكن تعرف مكتبة random جيدًا، يمكنك الرجوع إلى دليل:
# "توليد بيانات عشوائية في بايثون" لمزيد من المعلومات.
# شكل التطبيق النهائي:
# نافذة بها زر مكتوب عليه "Roll".
# عند الضغط عليه، يظهر رقم عشوائي بين 1 و 6.
# الحل

import random
import tkinter as tk
# تعريف دالة roll:
# هذه الدالة تُنفذ عندما يضغط المستخدم على زر "Roll".
def roll():
    lbl_result["text"] = str(random.randint(1, 6))


window = tk. Tk()
# التخطيط داخل النافذة

window.rowconfigure([0,1 ],minsize = 50, weight = 1)
window.columnconfigure(0 , minsize = 150, weight = 1)
# انشاء زرار
btn_roll =tk.Button(master = window, text = "Roll",command = roll )
btn_roll.grid(row =0, column = 0, sticky = "nswe" )

lbl_result = tk.Label(master = window, text = " ")
lbl_result.grid(row =1, column = 0, sticky = "nswe")
window.mainloop()
# خلاصة الكود:
# ينشئ نافذة فيها زر "Roll".
# عند الضغط على الزر، يولّد رقمًا عشوائيًا بين 1 و6 ويعرضه في النص الموجود تحت الزر.



