import os
import gradio as gr
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def write_story(idea, genre, length):
    prompt = f"اكتب قصة عن {idea} ونوعها {genre} وطولها {length}"
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction="انت كاتب قصص خياليه، مفهومه و بسيطة"
        )
    )
    return response.text

app = gr.Interface(
    fn=write_story,
    inputs=[
        gr.Textbox(label="فكرة القصة"),
        gr.Dropdown(["خيال علمي", "مغامرة", "غموض"], label="نوع القصة"),
        gr.Radio(["قصيرة", "متوسطة", "طويلة"], label="طول القصة")
    ],
    outputs=gr.Textbox(label="القصة"),
    title="كاتب القصص الذكي",
    theme=gr.themes.Soft(primary_hue="purple")
)

app.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
  
