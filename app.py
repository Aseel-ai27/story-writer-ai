
import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="كاتب القصص الذكي", page_icon="✨")
st.title("✨ كاتب القصص الذكي")

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

idea = st.text_input("فكرة القصة:")
genre = st.selectbox("نوع القصة:", ["خيال علمي","سوداوية","فانتازيا","سحرية","رومانسية", "مغامرة", "غموض", "دراما"])
length = st.radio("طول القصة:", ["قصيرة", "متوسطة", "طويلة"], horizontal=True)

if st.button("اكتب القصة 🚀", type="primary"):
    if idea:
        with st.spinner("جاري كتابة القصة..."):
            try:
                prompt = f"اكتب قصة عن {idea} ونوعها {genre} وطولها {length}"
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction="أنت كاتب قصص إبداعية، مفهومة وبسيطة، وتكتب قصصاً درامية وخيالية آمنة ومناسبة لجميع الأعمار."
                    )
                )
                if response.text:
                    st.write(response.text)
                else:
                    st.info("لم أتمكن من كتابة هذه الفكرة، جرب صياغتها بطريقة أخرى!")
            except Exception as e:
                st.error("حدث ضغط على الخادم أو الفكرة غير مسموح بها، حاول مرة أخرى بعد ثوانٍ!")
    else:
        st.warning("من فضلك اكتب فكرة القصة أولاً!")



        
