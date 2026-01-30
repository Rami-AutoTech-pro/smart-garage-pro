import streamlit as st
import pandas as pd
from fpdf import FPDF
import datetime
import os

# --- 1. إعدادات الأمان ---
# كلمة المرور الافتراضية هي 2026، سنقوم بتغييرها لاحقاً من موقع الاستضافة
ADMIN_PASSWORD = st.secrets.get("ADMIN_PASSWORD", "2026")

# --- 2. تهيئة قاعدة البيانات المحلية ---
st.set_page_config(page_title="Rami-AutoTech Pro", page_icon="🛠️", layout="wide")

if not os.path.isfile('database.csv'):
    df = pd.DataFrame(columns=['التاريخ', 'اسم الزبون', 'الهاتف', 'السيارة', 'العطل', 'الحالة', 'المبلغ'])
    df.to_csv('database.csv', index=False)

# --- 3. نظام حماية الدخول ---
if 'auth' not in st.session_state:
    st.session_state['auth'] = False

if not st.session_state['auth']:
    st.title("🔐 Rami-AutoTech | نظام الإدارة الآمن")
    password = st.text_input("أدخل رمز الوصول الخاص بالمدير", type="password")
    if st.button("دخول"):
        if password == ADMIN_PASSWORD:
            st.session_state['auth'] = True
            st.rerun()
        else:
            st.error("❌ الرمز غير صحيح! الدخول ممنوع.")
    st.stop()

# --- 4. واجهة التطبيق الرئيسية ---
st.sidebar.title("🛠️ لوحة التحكم")
menu = ["🏠 الرئيسية", "📝 تسجيل زبون جديد", "📋 سجل الورشة", "💰 الفواتير"]
choice = st.sidebar.selectbox("اختر المهمة:", menu)

# جلب البيانات
df = pd.read_csv('database.csv')

if choice == "🏠 الرئيسية":
    st.title("📊 حالة الورشة اليوم")
    col1, col2 = st.columns(2)
    col1.metric("إجمالي المداخيل", f"{df['المبلغ'].sum()} DH")
    col2.metric("عدد العمليات", len(df))

elif choice == "📝 تسجيل زبون جديد":
    st.title("🚗 تسجيل دخول سيارة")
    with st.form("customer_form"):
        name = st.text_input("اسم الزبون")
        phone = st.text_input("رقم الهاتف")
        car = st.text_input("نوع السيارة")
        price = st.number_input("المبلغ (DH)", min_value=0)
        issue = st.text_area("وصف العطل")
        if st.form_submit_button("حفظ البيانات ✅"):
            new_row = [datetime.date.today(), name, phone, car, issue, "قيد العمل", price]
            df.loc[len(df)] = new_row
            df.to_csv('database.csv', index=False)
            st.success(f"تم تسجيل {name} بنجاح!")

elif choice == "📋 سجل الورشة":
    st.title("📋 أرشيف العمليات")
    st.dataframe(df, use_container_width=True)

# زر تسجيل الخروج
if st.sidebar.button("تسجيل الخروج 🚪"):
    st.session_state['auth'] = False
    st.rerun()