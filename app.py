import streamlit as st
import json
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

with open("knowledge_base.json","r") as f:
    kb = json.load(f)

st.title("Ayurveda-Allopathy Interaction Intelligence System")

herb = st.text_input("Enter Ayurvedic Herb")

drug = st.text_input("Enter Allopathic Drug")
if st.button("Check Interaction"):

    if herb in kb:

        found = False

        for item in kb[herb]["interactions"]:

            if drug.lower() in item["drug"].lower():

                found = True

                st.success("Interaction Found")
                
                st.subheader("🤖 AI Clinical Explanation")
                
                prompt = f"""
                    You are a Clinical Pharmacology Assistant.

                    Herb: {herb}

                    Botanical Name:
                    {kb[herb]['botanical_name']}

                    Phytochemical:
                    {kb[herb]['phytochemical']}

                    Enzyme:
                    {kb[herb]['enzyme']}

                    Drug:
                    {drug}

                    Severity:
                    {item['severity']}

                    Mechanism:
                    {item['mechanism']}

                    Recommendation:
                    {item['alternative']}

                    Explain this interaction in simple language.

                    Include:
                    1. Why the interaction happens
                    2. Potential risks
                    3. What the patient should watch for
                    4. Recommendation

                    Keep it professional but easy to understand.
                    """

                response = model.generate_content(prompt)

                st.write(response.text)


                
        if not found:
            st.warning("Drug not found")

    else:
        st.error("Herb not found")