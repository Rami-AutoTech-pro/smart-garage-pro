import streamlit as st
from PIL import Image
import time

# --- إعدادات الصفحة والهوية البصرية ---
st.set_page_config(
    page_title="Rami AutoTech Pro 2026",
    page_icon="🏎️",
    layout="wide"
)

# --- إضافة لمسة جمالية (خلفية وتنسيق أزرار) ---
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #e0e0e0;
    }
    .stButton>button {
        background: linear-gradient(45deg, #ff4b4b, #ff8f8f);
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: bold;
        padding: 15px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.4);
    }
    .status-box {
        padding: 20px;
        border-radius: 15px;
        background-color: #1a1c24;
        border: 1px solid #3d4455;
    }
    </style>
    """, unsafe_allow_html=True)

# --- نظام الحماية (تسجيل الدخول) ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)
st.sidebar.title("🔐 بوابة الوصول")
user_password = st.sidebar.text_input("أدخل الرقم السري الخاص بك", type="password")

# اغير الرقم السري هنا (مثلاً اجعله 2026)
SECRET_KEY = "2107080" 

if user_password == SECRET_KEY:
    st.sidebar.success("تم التحقق: مرحباً رامي")
    
    # --- رأس الصفحة ---
    st.title("🏎️ نظام كراج رامي الذكي - إصدار 2026")
    st.markdown("---")

    # --- القسم الأول: ماسح الكود الذكي ---
    st.header("📸 ماسح الأكواد والذكاء الاصطناعي")
    col_cam, col_info = st.columns([1, 1])

    with col_cam:
        barcode_img = st.camera_input("وجه الكاميرا لقطعة الغيار أو كود الفحص")

    with col_info:
        if barcode_img:
            with st.spinner('جاري تحليل الكود عبر الذكاء الاصطناعي...'):
                time.sleep(1.5) # محاكاة تفكير النظام
                st.subheader("📝 نتائج الفحص")
                st.markdown("""
                - **اسم القطعة:** وحدة استشعار تدفق الهواء (MAF Sensor)
                - **التشخيص الفصيح:** تعمل هذه القطعة على قياس كمية الهواء الداخلة للمحرك لضبط نسبة الوقود.
                - **الأعراض:** رجفة في المحرك أو زيادة استهلاك الوقود.
                - **الحل المقترح:** تنظيف الحساس بمنظف مخصص أو الاستبدال إذا كان تالفاً.
                - **مكان التوفر:** المخزن رقم 2 - الرف B.
                - **الثمن التقديري:** 850 DH.
                """)
        else:
            st.info("انتظار التقاط صورة لبدء التحليل الذكي...")

    st.markdown("---")

    # --- القسم الثاني: توثيق "قبل وبعد" ---
    st.header("🖼️ توثيق جودة العمل (قبل وبعد)")
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("⏪ حالة العطل (قبل)")
        file_before = st.file_uploader("ارفع صورة العطل", key="before_file")
        if file_before:
            st.image(file_before, use_container_width=True)

    with c2:
        st.subheader("⏩ حالة النجاح (بعد)")
        file_after = st.file_uploader("ارفع صورة النتيجة", key="after_file")
        if file_after:
            st.image(file_after, use_container_width=True)

    st.markdown("---")

    # --- القسم الثالث: لوحة الإدارة السريعة ---
    st.header("📊 ملخص عمليات اليوم")
    c_stat1, c_stat2, c_stat3 = st.columns(3)
    c_stat1.metric("السيارات قيد الإصلاح", "5")
    c_stat2.metric("السيارات الجاهزة", "12", "+2")
    c_stat3.metric("مداخيل اليوم", "4,200 DH")

    if st.button("حفظ العملية وإصدار تقرير للزبون"):
        st.balloons()
        st.success("تم حفظ البيانات بنجاح!")

else:
    # واجهة الدخول المبدئية
    st.warning("الرجاء إدخال كلمة السر في القائمة الجانبية لفتح النظام")
    st.image("https://img.freepik.com/free-vector/modern-car-silhouette_1017-7323.jpg", use_container_width=True)
    st.stop()