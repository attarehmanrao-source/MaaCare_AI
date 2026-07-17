# ---------------------------------
# MaaCare AI - Pregnancy Exercise Module
# ---------------------------------


def get_exercise_plan(month):


    exercise_plans = {


        1: {

            "title": "🌱 First Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Light walking
🧘 Gentle stretching
🌿 Relaxation breathing


""",

            "avoid": """

⚠️ Avoid:

❌ Heavy weight lifting
❌ Extreme workouts
❌ High impact activities

""",

            "tip": """

💡 Tip:

Always start slowly and listen to your body.

"""
        },


        2: {

            "title": "🌸 Second Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Daily light walk
🧘 Gentle yoga (doctor approved)
🤸 Light stretching

""",

            "avoid": """

⚠️ Avoid:

❌ Over exhaustion
❌ Risky movements

""",

            "tip": """

💡 Tip:

Stay hydrated before and after activity.

"""
        },


        3: {

            "title": "💗 Third Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Walking
🧘 Pregnancy stretching
🌿 Breathing exercises

""",

            "avoid": """

⚠️ Avoid:

❌ Activities with falling risk

""",

            "tip": """

💡 Tip:

Stop if you feel pain or discomfort.

"""
        },


        4: {

            "title": "🌺 Fourth Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Moderate walking
🧘 Prenatal yoga
🤸 Gentle movements

""",

            "avoid": """

⚠️ Avoid:

❌ Jumping exercises
❌ Heavy training

""",

            "tip": """

💡 Tip:

Comfortable clothing and shoes are recommended.

"""
        },


        5: {

            "title": "🍼 Fifth Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Walking
🧘 Stretching
🌿 Breathing exercises

""",

            "avoid": """

⚠️ Avoid:

❌ Exercises causing abdominal pressure

""",

            "tip": """

💡 Tip:

Take breaks during exercise.

"""
        },


        6: {

            "title": "🤰 Sixth Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Light walking
🧘 Prenatal movements
🌸 Relaxation exercises

""",

            "avoid": """

⚠️ Avoid:

❌ Long exhausting sessions

""",

            "tip": """

💡 Tip:

Discuss exercise routine with doctor.

"""
        },


        7: {

            "title": "👼 Seventh Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Short walks
🧘 Gentle stretching
🌿 Breathing practice

""",

            "avoid": """

⚠️ Avoid:

❌ Balance-risk activities

""",

            "tip": """

💡 Tip:

Focus on comfort and safety.

"""
        },


        8: {

            "title": "🌷 Eighth Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Slow walking
🧘 Relaxation exercises

""",

            "avoid": """

⚠️ Avoid:

❌ Over activity
❌ Heavy movements

""",

            "tip": """

💡 Tip:

Rest whenever your body needs it.

"""
        },


        9: {

            "title": "🎀 Ninth Month Exercise Guide",

            "safe": """

✅ Recommended:

🚶 Gentle walking
🌿 Breathing exercises
🧘 Relaxation

""",

            "avoid": """

⚠️ Avoid:

❌ Exhausting workouts

""",

            "tip": """

💡 Tip:

Follow your doctor's advice before any activity.

"""
        }

    }


    return exercise_plans.get(
        month,
        None
    )



# ---------------------------------
# General Exercise Safety
# ---------------------------------

def exercise_warning():


    return """

🚨 Stop exercise and seek medical advice if:

• Severe pain occurs
• Bleeding happens
• Dizziness appears
• Breathing difficulty occurs
• Doctor advised restriction


"""



# ---------------------------------
# Basic Exercise List
# ---------------------------------

def get_basic_exercises():


    return [

        "🚶 Walking",

        "🧘 Prenatal Yoga (Doctor Approved)",

        "🌿 Breathing Exercises",

        "🤸 Gentle Stretching"

    ]