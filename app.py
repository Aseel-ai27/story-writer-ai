import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="كاتب القصص الذكي", page_icon="✨")
st.title("✨ كاتب القصص الذكي")

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

idea = st.text_input("فكرة القصة:")
genre = st.selectbox("نوع القصة:", ["خيال علمي", "مغامرة","رومانسية","فانتزيا","سحر","سوداوية", "غموض"])
length = st.radio("طول القصة:", ["قصيرة", "متوسطة", "طويلة"], horizontal=True)

if st.button("اكتب القصة 🚀", type="primary"):
    if idea:
        with st.spinner("جاري كتابة القصة..."):
            prompt = f"اكتب قصة عن {idea} ونوعها {genre} وطولها {length}"
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction="انت كاتب قصص خياليه، مفهومه و بسيطة"
                )
            )
            st.write(response.text)
    else:
        st.warning("من فضلك اكتب فكرة القصة أولاً!")
        
