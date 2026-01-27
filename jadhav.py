import streamlit as st
st.logo("C:\\Users\\admin\\Kamlesh\\Car\\artifacts\\images\\logo.png")
st.title("Welcome to Indian Airline Web page")
st.header("Indian Airlines Feedback Form")
name = st.text_input(" Enter your name")
gender = st.selectbox(" Select your gender", ["Male", "Female", "Other"])
comments = st.text_area(" Any additional comments or suggestions?") 
if st.button("Submit"):
    st.success("Thank you for your feedback!")
