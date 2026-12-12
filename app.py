import streamlit as st

st.set_page_config(page_title="OutcomeAtlas")

st.title("Welcome to OutcomeAtlas ❤️")

st.write("Your website is working!")

name = st.text_input("Enter your name")

if name:
    st.success(f"Welcome, {name}!")

options = [
    "கல்வி",
    "வேலைவாய்ப்பு",
    "அரசு சேவைகள்",
    "அன்றாட வாழ்க்கை",
    "தொழில்நுட்பம்"
]

choice = st.selectbox("Select a category", options)

st.success(f"You selected: {choice}")