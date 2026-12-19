import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="كاتب القصص الذكي", page_icon="✨")
st.title("✨ كاتب القصص الذكي")

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

idea = st.text_input("فكرة القصة:")
genre = st.selectbox("نوع القصة:", ["خيال علمي", "مغامرة" 
                                "سوداوية","انتقام","رومانسية","غموض","عودة بالزمن", "دراما",])
length = st.radio("طول القصة:", ["قصيرة", "متوسطة", "طويلة"], horizontal=True)

def generate_story(prompt):
    config = types.GenerateContentConfig(
        system_instruction="أنت كاتب قصص إبداعية، مفهومة وبسيطة، وتكتب قصصاً درامية وخيالية آمنة ومناسبة لجميع الأعمار."
    )
    try:
        return client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=config
        )
    except Exception:
        # الخطة البديلة في حالة ضغط السيرفر
        return client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt,
            config=config
        )

if st.button("اكتب القصة 🚀", type="primary"):
    if idea:
        with st.spinner("جاري كتابة القصة..."):
            try:
                prompt = f"اكتب قصة عن {idea} ونوعها {genre} وطولها {length}"
                response = generate_story(prompt)
                st.write(response.text)
            except Exception as e:
                st.error("خوادم الذكاء الاصطناعي مشغولة جداً حالياً، يرجى المحاولة بعد دقيقة.")
    else:
        st.warning("من فضلك اكتب فكرة القصة أولاً!")
        



        
