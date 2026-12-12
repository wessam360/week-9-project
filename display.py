
import streamlit as st

def show_details(data):

    st.header("Registration Details")

    st.success("Registration Successful!")

    st.write("Name:", data["name"])
    st.write("Description:", data["description"])
    st.write("Age:", data["age"])
    st.write("Course:", data["course"])
    st.write("Skills:", data["skills"])
    st.write("Gender:", data["gender"])

    st.write("Notifications:", data["notifications"])
    st.write("Score:", data["score"])

    st.write("Date:", data["date"])
    st.write("Time:", data["time"])

    st.write("Favorite Color:", data["color"])
    st.write("Feedback:", data["feedback"])
    st.write("Uploaded File:", data["file"])
