# ---------------------------------
# MaaCare AI - Pregnancy Reminder Module
# ---------------------------------


from datetime import datetime, timedelta



# ---------------------------------
# Doctor Appointment Reminder
# ---------------------------------

def create_doctor_reminder(
        appointment_date,
        doctor_name="Doctor"
):


    today = datetime.today().date()


    days_left = (
        appointment_date - today
    ).days


    if days_left < 0:

        return """

⚠️ Your appointment date has passed.

Please schedule a new checkup.

"""


    elif days_left == 0:

        return f"""

🩺 Reminder:

Today is your appointment with
{doctor_name}.

"""


    else:

        return f"""

🩺 Doctor Appointment Reminder

Doctor:
{doctor_name}

Days remaining:
{days_left} days

"""



# ---------------------------------
# Monthly Pregnancy Reminders
# ---------------------------------

def get_monthly_reminders(month):


    reminders = {


        1: [

            "💊 Ask doctor about prenatal vitamins",

            "🥗 Start healthy eating habits",

            "🩺 Plan first pregnancy checkup"

        ],



        2: [

            "💧 Drink enough water",

            "😴 Maintain proper sleep",

            "🩺 Continue prenatal care"

        ],



        3: [

            "🩺 Schedule regular checkup",

            "🥗 Focus on balanced diet",

            "🚶 Light activity if approved"

        ],



        4: [

            "🩺 Follow medical appointments",

            "🥛 Increase calcium rich foods",

            "🧘 Practice relaxation"

        ],



        5: [

            "👶 Monitor baby movements",

            "🥗 Maintain nutrition",

            "🩺 Follow doctor advice"

        ],



        6: [

            "🩺 Regular health monitoring",

            "💧 Stay hydrated",

            "😴 Take enough rest"

        ],



        7: [

            "👶 Track baby movements",

            "🎒 Prepare birth planning",

            "🩺 Attend scheduled visits"

        ],



        8: [

            "🏥 Prepare hospital essentials",

            "🩺 More frequent checkups",

            "🌸 Take proper rest"

        ],



        9: [

            "🎀 Stay ready for delivery",

            "🩺 Follow doctor's instructions",

            "🚨 Know emergency signs"

        ]

    }


    return reminders.get(

        month,

        []

    )



# ---------------------------------
# Daily Care Reminders
# ---------------------------------

def daily_reminders():


    return [

        "💧 Drink enough water",

        "🥗 Eat healthy meals",

        "🚶 Take safe movement",

        "😴 Sleep properly",

        "💗 Take care of mental health"

    ]



# ---------------------------------
# Weekly Reminder Generator
# ---------------------------------

def weekly_checklist():


    return {

        "Monday":

        "🥗 Plan healthy meals",


        "Tuesday":

        "🚶 Light activity",


        "Wednesday":

        "🩺 Check health updates",


        "Thursday":

        "💧 Focus on hydration",


        "Friday":

        "🧘 Relaxation time",


        "Saturday":

        "👨‍👩‍👧 Family support time",


        "Sunday":

        "📅 Plan next week"

    }