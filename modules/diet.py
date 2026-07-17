# ---------------------------------
# MaaCare AI - Pregnancy Diet Module
# ---------------------------------


def get_diet_plan(month):


    diet_plans = {


        1: {

            "title": "🌱 First Month Diet Plan",

            "foods": """

🥗 Recommended Foods:

✅ Folic acid rich foods
✅ Green vegetables
✅ Fresh fruits
✅ Eggs
✅ Milk
✅ Whole grains
✅ Nuts

""",

            "avoid": """

🚫 Avoid:

❌ Smoking
❌ Alcohol
❌ Unnecessary medicines
❌ Raw or unsafe foods

""",

            "water_sleep": """

💧 Water:
Drink enough water daily.

😴 Sleep:
Try to maintain 7-9 hours sleep.

"""
        },


        2: {

            "title": "🌸 Second Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Protein rich foods
✅ Fruits
✅ Vegetables
✅ Dairy products
✅ Healthy snacks

""",

            "avoid": """

🚫 Avoid:

❌ Too much caffeine
❌ Junk food
❌ Unwashed foods

""",

            "water_sleep": """

💧 Stay hydrated.

😴 Take proper rest.

"""
        },


        3: {

            "title": "💗 Third Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Iron rich foods
✅ Lentils
✅ Vegetables
✅ Fish (doctor approved)
✅ Protein foods

""",

            "avoid": """

🚫 Avoid:

❌ Raw seafood
❌ Excess sugar

""",

            "water_sleep": """

💧 Drink water regularly.

😴 Maintain sleep routine.

"""
        },


        4: {

            "title": "🌺 Fourth Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Calcium foods
✅ Milk
✅ Yogurt
✅ Green vegetables
✅ Nuts

""",

            "avoid": """

🚫 Avoid:

❌ Processed foods
❌ Excess oily foods

""",

            "water_sleep": """

💧 Hydration is important.

😴 Sleep comfortably.

"""
        },


        5: {

            "title": "🍼 Fifth Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Protein
✅ Fruits
✅ Vegetables
✅ Whole grains
✅ Healthy fats

""",

            "avoid": """

🚫 Avoid:

❌ High sugar drinks
❌ Unhealthy snacks

""",

            "water_sleep": """

💧 Drink sufficient water.

😴 Take rest when needed.

"""
        },


        6: {

            "title": "🤰 Sixth Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Iron rich foods
✅ Calcium sources
✅ Protein meals
✅ Fresh fruits

""",

            "avoid": """

🚫 Avoid:

❌ Excess salt
❌ Unsafe foods

""",

            "water_sleep": """

💧 Maintain hydration.

😴 Good sleep is important.

"""
        },


        7: {

            "title": "👼 Seventh Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Balanced meals
✅ Protein
✅ Vegetables
✅ Fruits
✅ Healthy snacks

""",

            "avoid": """

🚫 Avoid:

❌ Heavy unhealthy meals

""",

            "water_sleep": """

💧 Drink enough fluids.

😴 Rest properly.

"""
        },


        8: {

            "title": "🌷 Eighth Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Energy rich healthy foods
✅ Protein
✅ Calcium
✅ Iron foods

""",

            "avoid": """

🚫 Avoid:

❌ Raw foods
❌ Excess caffeine

""",

            "water_sleep": """

💧 Stay hydrated.

😴 Sleep comfortably.

"""
        },


        9: {

            "title": "🎀 Ninth Month Diet Plan",

            "foods": """

🥗 Recommended:

✅ Light nutritious meals
✅ Fruits
✅ Vegetables
✅ Protein foods
✅ Plenty of fluids

""",

            "avoid": """

🚫 Avoid:

❌ Heavy unhealthy foods

""",

            "water_sleep": """

💧 Drink enough water.

😴 Take adequate rest.

"""
        }

    }


    return diet_plans.get(
        month,
        None
    )



# ---------------------------------
# Food Category Helper
# ---------------------------------

def get_food_categories():


    return {

        "🥬 Vegetables":

        [
            "Spinach",
            "Carrot",
            "Broccoli"
        ],


        "🍎 Fruits":

        [
            "Apple",
            "Banana",
            "Orange"
        ],


        "🥛 Dairy":

        [
            "Milk",
            "Yogurt",
            "Cheese"
        ],


        "🥜 Healthy Snacks":

        [
            "Nuts",
            "Seeds"
        ]

    }