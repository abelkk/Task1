import streamlit as st
import pandas as pd

# Page config
st.set_page_config(page_title="AI Impact Dashboard", layout="wide")

# Load data
df = pd.read_csv("data/data.csv")

# Title
st.title(" AI Impact on Jobs Dashboard")
st.write("An analysis of AI adoption, automation, and layoff risk.")


st.header("Key Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Average Age", round(df["Age"].mean(), 1))

with col2:
    st.metric("Experience", round(df["Years_of_Experience"].mean(), 1))

with col3:
    st.metric("AI Tools Used", round(df["Number_of_AI_Tools_Used"].mean(), 1))

with col4:
    st.metric("Automation", f"{round(df['Tasks_Automated_Percentage'].mean(),1)}%")