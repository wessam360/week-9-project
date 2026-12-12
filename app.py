
import streamlit as st

from widgets import student_form
from display import show_details

st.set_page_config(
    page_title="Student Registration",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Registration App")

st.write(
    "Fill out the form below to register as a student."
)

data = student_form()

if data is not None:
    show_details(data)
