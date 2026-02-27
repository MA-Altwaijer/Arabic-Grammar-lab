import streamlit as st
import google.generativeai as genai

# إعدادات الواجهة
st.set_page_config(page_title="المختبر النحوي التكيفي", layout="wide")

# محرك التأمين: يقرأ المفتاح من إعدادات الموقع المخفية (Secrets)
try:
    API_KEY = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=API_KEY)
except:
    st.error("خطأ في إعدادات التأمين: يرجى إضافة المفتاح في Secrets.")

model = genai.GenerativeModel('gemini-1.5-flash')

# القائمة الجانبية للتكيف اللساني
with st.sidebar:
    st.header("⚙️ إعدادات المختبر")
    student_lang = st.selectbox("اللغة الأم للطالب:", ["الصينية", "الفرنسية", "التركية", "الإنجليزية", "أخرى"])
    st.info(f"المختبر مخصص الآن لمعالجة صعوبات متحدثي ({student_lang}).")

st.markdown("<h1 style='text-align: center; color: #1E3A8A;'>المختبر النحوي التكيفي الذكي</h1>", unsafe_allow_html=True)

sentence = st.text_input("أدخل الجملة للتحليل اللساني ومعالجة الصعوبات:")

if sentence:
    with st.spinner('جاري التحليل والمعالجة اللسانية...'):
        prompt = f"حلل الجملة ({sentence}) إعرابياً وبين بؤرة الصعوبة والتداخل اللساني لمتعلم لغته {student_lang} مع تقديم سبل المعالجة."
        try:
            response = model.generate_content(prompt)
            st.markdown(f"<div style='direction: rtl; text-align: right; background-color: #f8f9fa; padding: 20px; border-radius: 10px;'>{response.text}</div>", unsafe_allow_html=True)
        except Exception as e:
            st.warning("المحرك مشغول حالياً، يرجى إعادة المحاولة بعد ثوانٍ.")

st.markdown(f"<p style='text-align: center; color: gray;'>إعداد: د. مبروكة أبوالقاسم التويجر</p>", unsafe_allow_html=True)