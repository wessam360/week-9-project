Student Registration App

A simple student registration system built using Python, Streamlit, and Pandas.

Features
Student registration form
Streamlit input widgets
File uploading
Save uploaded files in the uploads/ folder
Store student records in students.csv
View and edit student records
Download student data as CSV
Project Structure
text
streamlit_student_app/
│
├── app.py
├── widgets.py
├── display.py
├── storage.py
├── requirements.txt
├── README.md
│
├── uploads/
└── students.csv

Requirements
Python 3.9+
Streamlit
Pandas
Installation

1. Install dependencies

bash
pip install -r requirements.txt


2. Run the application

bash
streamlit run app.py


3. Open in browser

text
http://localhost:8501

Data Storage
Uploaded files are saved in the uploads/ folder.
Student records are saved in students.csv.
Records can be viewed and edited from the Streamlit frontend.
Student data can be downloaded as a CSV file.
Technologies Used
Python
Streamlit
Pandas
CSV