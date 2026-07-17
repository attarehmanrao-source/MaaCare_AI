import streamlit as st
from PIL import Image
from datetime import datetime
import os

# Modules
from modules.pregnancy import calculate_pregnancy, get_month_information
from modules.diet import get_diet_plan
from modules.exercise import get_exercise_plan
from modules.emergency import get_emergency_guidance, emergency_checklist
from modules.mood import get_mood_options, get_mood_support, pregnancy_mood_info
from modules.reminders import get_monthly_reminders, daily_reminders
from modules.chatbot import ask_maacare_ai, get_sample_questions

# Page Setup
st.set_page_config(page_title="MaaCare AI", page_icon="🌸", layout="wide")

# CSS
st.markdown("""
<style>
.stApp { background:#FFF7FA; color:black; }
.title { text-align:center; font-size:55px; font-weight:bold; animation:glow 2s infinite alternate; }
@keyframes glow { from { text-shadow:0 0 5px pink; } to { text-shadow:0 0 25px hotpink; } }
.hadith-box { background: #fdf2f8; padding: 20px; border-radius: 15px; border-left: 5px solid #ec4899; }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">🌸 MaaCare AI 🌸</div>', unsafe_allow_html=True)
st.markdown('<h3 style="text-align:center">AI Pregnancy & Mother Care Assistant 🤰</h3>', unsafe_allow_html=True)

# Image Display
image_path = "assets/my_photo.jpg"
if os.path.exists(image_path):
    st.image(Image.open(image_path), width=300)

# Sidebar: Date and Hadith
st.sidebar.title("📅 Today's Date")
st.sidebar.write(datetime.now().strftime("%Y-%m-%d"))

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div class="hadith-box">
<h4 style="color:#ec4899">🌸 ماں کی خدمت کی تاکید 🌸</h4>
<p>ایک شخص نے رسول اللہ ﷺ سے پوچھا:<br>
"میرے حسنِ سلوک کا سب سے زیادہ حق دار کون ہے؟"<br>
آپ ﷺ نے فرمایا: "تمہاری ماں۔"<br>
اس نے پوچھا: پھر کون؟<br>
آپ ﷺ نے فرمایا: "تمہاری ماں۔"<br>
پھر پوچھا: پھر کون؟<br>
آپ ﷺ نے فرمایا: "تمہاری ماں۔"<br>
پھر فرمایا: "تمہارا باپ۔"<br>
<small>(صحیح البخاری، صحیح مسلم)</small></p>
</div>
""", unsafe_allow_html=True)

# Menu
menu = st.sidebar.radio("Choose Feature", [
    "🤰 Pregnancy Tracker", "🥗 Diet Planner", "🧘 Exercise Guide", 
    "🚨 Emergency Help", "💗 Mood Support", "🩺 Reminders", "🤖 AI Assistant"
])

# Logic Blocks
if menu == "🤰 Pregnancy Tracker":
    st.header("🤰 Pregnancy Tracker")
    date = st.date_input("Select Last Period Date")
    if st.button("Calculate"):
        result = calculate_pregnancy(datetime.combine(date, datetime.min.time()))
        if "error" not in result:
            st.success(f"Weeks: {result['weeks']}\nMonth: {result['month']}\nDue Date: {result['due_date']}")
            info = get_month_information(result["month"])
            if info:
                st.subheader(info["title"])
                st.write(info["baby"], info["mother"], info["diet"])

elif menu == "🥗 Diet Planner":
    st.header("🥗 Pregnancy Diet Planner")
    month = st.selectbox("Select Month", range(1, 10))
    plan = get_diet_plan(month)
    st.subheader(plan["title"])
    st.write(plan["foods"], plan["avoid"], plan["water_sleep"])

elif menu == "🧘 Exercise Guide":
    st.header("🧘 Exercise Guide")
    month = st.selectbox("Pregnancy Month", range(1, 10))
    exercise = get_exercise_plan(month)
    st.subheader(exercise["title"])
    st.write(exercise["safe"], exercise["avoid"], exercise["tip"])

elif menu == "🚨 Emergency Help":
    st.header("🚨 Emergency Guidance")
    for item in emergency_checklist():
        st.warning(item)
    st.write(get_emergency_guidance())

elif menu == "💗 Mood Support":
    st.header("💗 Mood Support")
    st.write(pregnancy_mood_info())
    mood = st.selectbox("How are you feeling?", get_mood_options())
    st.info(get_mood_support(mood))

elif menu == "🩺 Reminders":
    st.header("🩺 Pregnancy Reminders")
    month = st.selectbox("Select Month", range(1, 10))
    for reminder in get_monthly_reminders(month):
        st.success(reminder)
    st.divider()
    st.subheader("Daily Care")
    for item in daily_reminders():
        st.info(item)

elif menu == "🤖 AI Assistant":
    st.header("🤖 MaaCare AI Assistant")
    for q in get_sample_questions():
        st.caption(q)
    question = st.text_input("Ask your question")
    if st.button("Get Answer"):
        st.write(ask_maacare_ai(question))

# Footer with Name
st.divider()
st.markdown("""
<center>
🌸 MaaCare AI <br>
Designed by: <b>Atta Rehman Rao</b> <br>
<a href="https://www.facebook.com">Connect on Facebook</a>
</center>
""", unsafe_allow_html=True)