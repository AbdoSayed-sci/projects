import streamlit as st
from groq import Groq


try:
    api_key = st.secrets["GROQ_API_KEY"]
except KeyError:
    st.error("Missing Groq API Key! Please configure GROQ_API_KEY in Streamlit Secrets.")
    st.stop()

client = Groq(api_key=api_key)
MODEL_CHOICE = "llama-3.1-8b-instant"


def get_ai_insight(eq_name, inputs, result):
    system_prompt = (
        "You are a supportive, grounded Health Biophysics academic peer simulator. "
        "Your job is to provide context for calculated values, NOT to audit or contest "
        "the numerical correctness of the math provided. Assume the math is 100% correct. "
        "Strictly avoid phrases like 'however', 'but', or implying the calculation is wrong. "
        "Keep your response strictly under 3 sentences, encouraging and clear. The last sentence "
        "should be a fun fact about the result's context. Curate the responses' context according to "
        "ICRP and IAEA."
    )

    user_prompt = (
        f"The user used the {eq_name} equation with inputs {inputs} and successfully "
        f"derived a final result of {result}. Provide a brief, practical, real-world "
        "comparison or clinical context for what this metric represents."
    )

    try:
        completion = client.chat.completions.create(
            model=MODEL_CHOICE,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.6,
        )
        return completion.choices[0].message.content
    except Exception as error:
        return f"Could not generate AI insight: {error}"
