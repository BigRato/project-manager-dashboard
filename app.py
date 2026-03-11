import streamlit as st
import pandas as pd

st.set_page_config(page_title="Project Manager Dashboard", layout="wide")

st.title("📊 Project Manager Dashboard")
st.write("Created by Davi Cunha – IT Project Management")

# Load data
df = pd.read_csv("tasks.csv")

# Metrics
total_tasks = len(df)
completed_tasks = len(df[df["status"] == "Done"])
in_progress = len(df[df["status"] == "In Progress"])

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total_tasks)
col2.metric("Completed Tasks", completed_tasks)
col3.metric("Tasks In Progress", in_progress)

st.subheader("📋 Project Tasks")

st.dataframe(df)

# Priority chart
st.subheader("📈 Tasks by Priority")

priority_counts = df["priority"].value_counts()

st.bar_chart(priority_counts)

# Status chart
st.subheader("📊 Tasks by Status")

status_counts = df["status"].value_counts()

st.bar_chart(status_counts)

st.subheader("👤 About")

st.write("""
**Davi Cunha**

Computer Science graduate from the University of Brasília (UnB)  
Postgraduate in IT Project Management  

Interested in agile methodologies, project organization, and technology solutions.
""")
