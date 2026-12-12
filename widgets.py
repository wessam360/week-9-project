
import streamlit as st

def student_form():

    st.header("Student Information")

    # Button
    if st.button("Click Me"):
        st.success("Welcome to Student Registration!")

    # Text Input
    name = st.text_input(
        "Enter your name",
        placeholder="Your name"
    )

    # Text Area
    description = st.text_area(
        "Enter description",
        height=100
    )

    # Number Input
    age = st.number_input(
        "Enter age",
        min_value=1,
        max_value=100,
        value=18
    )

    # Selection Widgets
    course = st.selectbox(
        "Select course",
        ["Python", "AI", "Web Development"]
    )

    skills = st.multiselect(
        "Select skills",
        ["Python", "NumPy", "Pandas", "SQL"]
    )

    gender = st.radio(
        "Select gender",
        ["Male", "Female", "Other"]
    )

    # Checkbox and Toggle
    agree = st.checkbox("Accept terms and conditions")

    notifications = st.toggle(
        "Enable notifications"
    )

    # Slider
    score = st.slider(
        "Select score",
        0, 100,45
    )

    # Date and Time
    date = st.date_input("Select date")
    time = st.time_input("Select time")

    # Color Picker
    color = st.color_picker(
        "Choose a color",
        "#2563EB"
    )

    # File Upload
    uploaded_file = st.file_uploader(
        "Upload a file",
        type=["csv", "pdf", "txt", "png"]
    )

    if uploaded_file is not None:
        st.success("File uploaded successfully!")
        st.write("File name:", uploaded_file.name)

    # Feedback
    feedback = st.feedback("thumbs")

    # Submit Button
    submit = st.button("Submit Registration")

    if submit:
        if name and agree:
            return {
                "name": name,
                "description": description,
                "age": age,
                "course": course,
                "skills": skills,
                "gender": gender,
                "notifications": notifications,
                "score": score,
                "date": date,
                "time": time,
                "color": color,
                "feedback": feedback,
                "file": uploaded_file.name if uploaded_file else "No file"
            }

        else:
            st.warning("Enter your name and accept terms.")

    return None
