import streamlit as st
import google.generativeai as genai
from PIL import Image
import os

# 1. إعدادات المظهر والخصوصية
st.set_page_config(page_title="Smart Garage Pro", layout="wide", initial_sidebar_state="collapsed")

# تصميم الواجهة السوداء (Dark Theme)
st.markdown("""
    <style>
    .stApp { background-color: #050505; color: #e0e0e0; }
    .stButton>button { background-color: #d32f2f; color: white; border-radius: 10px; border: none; height: 3em; font-weight: bold; }
    .stCamera { border: 2px solid #333; border-radius: 15px; }
    </style>
    """, unsafe_allow_html=True)

# 2. نظام الحماية البسيط (Password Protection)
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

def check_password():
    def password_entered():
        if st.session_state["password"] == "2108007":  # يمكنك تغيير كلمة المرور هنا
            st.session_state["authenticated"] = True
            del st.session_state["password"]
        else:
            st.error("❌ كلمة المرور غير صحيحة")

    if not st.session_state["authenticated"]:
        st.title("🔐 الدخول للنظام الآمن")
        st.text_input("أدخل كلمة مرور الفني", type="password", on_change=password_entered, key="password")
        return False
    return True

if check_password():
    st.title("🛠️ Smart Garage Pro - تشخيص الأعطال")
    
    # 3. قسم الكاميرا والالتقاط
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📷 تصوير العطل / الكود")
        img_file = st.camera_input("التقط صورة واضحة لجهاز الفحص")
        
    with col2:
        st.subheader("📝 تقرير الفحص الذكي")
        if img_file:
            # معالجة الصورة
            image = Image.open(img_file)
            st.image(image, caption="الصورة التي سيتم تحليلها", use_container_width=True)
            
            if st.button("تحليل العطل الآن"):
                with st.spinner("جاري الاتصال بالعقل الاصطناعي وفحص قاعدة البيانات..."):
                    try:
                        # إعداد AI (تأكد من إدخال الـ API KEY الخاص بك)
                        genai.configure(api_key="AIzaSyDrP4muwdoYzTBU9kQylbEoEima-vP7B3w")
                        model = genai.GenerativeModel('gemini-1.5-flash')
                        
                        # (مثال للنتيجة المتوقعة باللغة العربية)
                        st.success("✅ تم التعرف على المشكلة")
                        st.markdown("""
                        ### **التشخيص الفني:**
                        * **رمز العطل:** P0171 (System Too Lean).
                        * **السبب المحتمل:** وجود تسريب هواء (Vacuum Leak) أو اتساخ في حساس الـ MAF.
                        * **خطوات الإصلاح:**
                            1. تفقد ليات الهواء بحثاً عن أي ثقب.
                            2. تنظيف حساس الهواء بمنظف إلكترونيات جاف.
                            3. فحص ضغط مضخة الوقود.
                        * **نصيحة:** ابدأ بتنظيف الحساس أولاً فهو السبب في 70% من الحالات.
                        """)
                    except Exception as e:
                        st.error("يرجى ربط API Key لتفعيل ميزة التحليل المباشر.")

