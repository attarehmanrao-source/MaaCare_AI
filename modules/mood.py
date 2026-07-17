# ---------------------------------
# MaaCare AI - Pregnancy Mood Module
# ---------------------------------


# ---------------------------------
# Mood Options
# ---------------------------------

def get_mood_options():

    return [

        "😊 Happy",

        "🙂 Normal",

        "😟 Worried",

        "😢 Sad",

        "😰 Stressed",

        "😴 Tired"

    ]



# ---------------------------------
# Mood Support Messages
# ---------------------------------

def get_mood_support(mood):


    support = {


        "😊 Happy":

        """
        💗 Great!

        مثبت احساسات کو برقرار رکھیں۔

        Suggestions:

        🌸 اپنی پسند کی سرگرمیاں کریں
        🚶 ہلکی واک کریں
        👨‍👩‍👧 خاندان کے ساتھ وقت گزاریں

        """,



        "🙂 Normal":

        """
        🌿 Balanced Mood

        اپنے روزمرہ routine کو برقرار رکھیں۔

        Suggestions:

        🥗 Healthy food
        😴 Proper sleep
        💧 Enough water

        """,



        "😟 Worried":

        """
        💗 Feeling worried is common during pregnancy.

        Try:

        🧘 Deep breathing
        💬 کسی قریبی شخص سے بات کریں
        🩺 Doctor سے سوال پوچھیں

        """,



        "😢 Sad":

        """
        💗 Emotional changes pregnancy میں آ سکتے ہیں۔

        Try:

        🌸 آرام کریں
        👨‍👩‍👧 Support system سے بات کریں
        🧘 Relaxation کریں

        اگر اداسی مسلسل رہے تو healthcare provider سے بات کریں۔

        """,



        "😰 Stressed":

        """
        🌿 Stress Management:

        ✅ Deep breathing
        ✅ Light walk
        ✅ Meditation
        ✅ Proper rest

        """,



        "😴 Tired":

        """
        😴 Tiredness pregnancy میں عام ہو سکتی ہے۔

        Try:

        🛌 مناسب نیند
        🥗 Balanced diet
        💧 Hydration

        """

    }


    return support.get(

        mood,

        "Please select your mood."

    )



# ---------------------------------
# Pregnancy Mood Information
# ---------------------------------

def pregnancy_mood_info():


    return """

💗 Pregnancy Mood Changes

Pregnancy کے دوران hormones کی تبدیلی کی وجہ سے:

• Mood swings
• Emotional changes
• کبھی خوشی، کبھی اداسی

ہو سکتی ہے۔

Helpful habits:

🌸 کافی آرام
🥗 اچھی غذا
💬 Support system سے بات
🧘 Relaxation activities

"""



# ---------------------------------
# Relaxation Activities
# ---------------------------------

def relaxation_activities():


    return [

        "🧘 Deep Breathing",

        "🚶 Light Walking",

        "🎵 Relaxing Music",

        "📖 Reading",

        "💬 Talking With Family"

    ]