# ---------------------------------
# MaaCare AI - Groq Chatbot Module
# ---------------------------------

import streamlit as st
from groq import Groq



# ---------------------------------
# Groq Client Setup
# ---------------------------------

def get_groq_client():

    """
    Groq API connection.

    Note:
    API Key will be added through Streamlit settings.
    Do not upload API keys to GitHub.
    """

    try:

        api_key = st.secrets["GROQ_API_KEY"]


        client = Groq(
            api_key=api_key
        )


        return client


    except Exception:

        return None




# ---------------------------------
# AI Response Function
# ---------------------------------

def ask_maacare_ai(user_question):


    client = get_groq_client()


    if client is None:

        return """

⚠️ Groq AI connection is not configured yet.

Please add your Groq API Key in Streamlit settings.

"""


    try:


        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",


            messages=[

                {

                    "role":"system",

                    "content":
                    """
                    You are MaaCare AI,
                    a pregnancy and mother care assistant.

                    Provide helpful pregnancy information.

                    Important:
                    - Do not replace doctors.
                    - For emergency symptoms advise medical help.
                    - Give safe general guidance.
                    """

                },


                {

                    "role":"user",

                    "content": user_question

                }

            ],

            temperature=0.5

        )


        answer = (
            response
            .choices[0]
            .message
            .content
        )


        return answer



    except Exception as e:


        return f"""

⚠️ AI response error:

{str(e)}

"""



# ---------------------------------
# Suggested Questions
# ---------------------------------

def get_sample_questions():


    return [

        "🤰 First month pregnancy میں کیا احتیاط کرنی چاہیے؟",

        "🥗 Pregnancy میں کون سی غذا بہتر ہے؟",

        "💗 Mood swings کیوں ہوتے ہیں؟",

        "🩺 Doctor سے پہلا checkup کب کروانا چاہیے؟",

        "🚨 Pregnancy میں خطرے کی علامات کیا ہیں؟"

    ]