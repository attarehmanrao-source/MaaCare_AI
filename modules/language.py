# ---------------------------------
# MaaCare AI - Language Module
# ---------------------------------

import json
import os



# ---------------------------------
# Load Language Data
# ---------------------------------

def load_languages():

    file_path = "data/languages.json"


    if not os.path.exists(file_path):

        return {}


    try:

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)


        return data.get(
            "languages",
            {}
        )


    except Exception:

        return {}



# ---------------------------------
# Get Available Languages
# ---------------------------------

def get_language_list():

    languages = load_languages()


    return list(
        languages.keys()
    )



# ---------------------------------
# Get Translation
# ---------------------------------

def translate(
    language,
    key
):


    languages = load_languages()


    if language in languages:

        return languages[language].get(

            key,

            key

        )


    return key



# ---------------------------------
# Default Language Text
# ---------------------------------

def default_texts():


    return {

        "welcome":
        "Welcome to MaaCare AI",

        "pregnancy_tracker":
        "Pregnancy Tracker",

        "diet_plan":
        "Diet Plan",

        "exercise":
        "Exercise Guide",

        "doctor":
        "Doctor Reminder",

        "emergency":
        "Emergency Help",

        "chat":
        "Ask MaaCare AI"

    }