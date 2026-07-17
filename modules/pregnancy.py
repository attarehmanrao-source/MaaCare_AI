from datetime import datetime, timedelta


# ---------------------------------
# Pregnancy Calculator
# ---------------------------------

def calculate_pregnancy(last_period_date):

    today = datetime.today()

    pregnancy_days = (today - last_period_date).days


    if pregnancy_days < 0:
        return {
            "error": "Invalid date selected"
        }


    pregnancy_weeks = pregnancy_days // 7


    if pregnancy_weeks > 42:
        pregnancy_weeks = 42


    pregnancy_month = min(
        (pregnancy_weeks // 4) + 1,
        9
    )


    due_date = (
        last_period_date +
        timedelta(days=280)
    )


    return {

        "weeks": pregnancy_weeks,

        "month": pregnancy_month,

        "due_date":
        due_date.strftime("%d %B %Y")

    }



# ---------------------------------
# Month Wise Pregnancy Information
# ---------------------------------

def get_month_information(month):


    pregnancy_info = {


        1: {

            "title":
            "🌱 First Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Fertilization and implantation occurs
            • Early embryo development starts
            • Heart formation begins
            """,

            "mother":
            """
            🤰 Mother Care:

            • Take doctor advised folic acid
            • Drink enough water
            • Take proper rest
            • Avoid smoking and harmful substances
            """,

            "diet":
            """
            🥗 Diet:

            • Fresh fruits
            • Vegetables
            • Protein rich foods
            • Healthy meals
            """
        },


        2: {

            "title":
            "🌸 Second Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Major organs start developing
            • Brain development begins
            """,

            "mother":
            """
            🤰 Mother Care:

            • Manage nausea
            • Stay hydrated
            • Continue prenatal care
            """,

            "diet":
            """
            🥗 Diet:

            • Iron rich foods
            • Milk products
            • Healthy snacks
            """
        },


        3: {

            "title":
            "💗 Third Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Baby growth increases
            • Small movements begin
            """,

            "mother":
            """
            🤰 Mother Care:

            • Regular checkups
            • Light activity if approved
            """,

            "diet":
            """
            🥗 Diet:

            • Balanced meals
            • Fruits and vegetables
            """
        },


        4: {

            "title":
            "🌺 Fourth Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Bones and muscles develop
            • Growth becomes faster
            """,

            "mother":
            """
            🤰 Mother Care:

            • Maintain good posture
            • Follow doctor visits
            """,

            "diet":
            """
            🥗 Diet:

            • Calcium rich foods
            • Protein sources
            """
        },


        5: {

            "title":
            "🍼 Fifth Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Baby movements may be felt
            • Hearing development continues
            """,

            "mother":
            """
            🤰 Mother Care:

            • Monitor body changes
            • Continue healthy routine
            """,

            "diet":
            """
            🥗 Diet:

            • Nuts
            • Eggs
            • Vegetables
            """
        },


        6: {

            "title":
            "🤰 Sixth Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Brain development continues
            • Baby gains weight
            """,

            "mother":
            """
            🤰 Mother Care:

            • Regular medical checkups
            • Take adequate sleep
            """,

            "diet":
            """
            🥗 Diet:

            • Iron
            • Calcium
            • Protein
            """
        },


        7: {

            "title":
            "👼 Seventh Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Baby prepares for final growth
            • More movements can be noticed
            """,

            "mother":
            """
            🤰 Mother Care:

            • Prepare birth plan
            • Monitor baby movements
            """,

            "diet":
            """
            🥗 Diet:

            • Balanced nutrition
            • Plenty of fluids
            """
        },


        8: {

            "title":
            "🌷 Eighth Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Rapid weight gain
            • Final organ maturity
            """,

            "mother":
            """
            🤰 Mother Care:

            • More frequent checkups
            • Prepare hospital bag
            """,

            "diet":
            """
            🥗 Diet:

            • Healthy protein
            • Fresh foods
            """
        },


        9: {

            "title":
            "🎀 Ninth Month Pregnancy",

            "baby":
            """
            👶 Baby Development:

            • Baby is ready for birth
            """,

            "mother":
            """
            🤰 Mother Care:

            • Stay prepared
            • Follow doctor instructions
            • Watch warning signs
            """,

            "diet":
            """
            🥗 Diet:

            • Light healthy meals
            • Stay hydrated
            """
        }

    }


    return pregnancy_info.get(
        month,
        None
    )