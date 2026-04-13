import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.title("🧠 AI Life OS")

tasks = st.text_area("Enter your tasks")
hours = st.slider("Hours available", 1, 16, 8)
energy = st.selectbox("Energy level", ["Low", "Medium", "High"])

if st.button("Plan My Day"):
    prompt = f"Tasks: {tasks}, Hours: {hours}, Energy: {energy}. Make a simple daily plan."

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    st.write(response.choices[0].message.content)

question = st.text_input("What should I do now?")

if st.button("Get Decision"):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": question}]
    )

    st.write(response.choices[0].message.content)
