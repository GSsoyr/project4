import streamlit as st
import pandas as pd

st.title("📊 Анкета – оценки на ученици")

# Инициализация на данните
if "grades" not in st.session_state:
    st.session_state.grades = {
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0
    }

st.subheader("Въведи оценка")

grade = st.selectbox("Избери оценка:", list(st.session_state.grades.keys()))

if st.button("Запази оценката"):
    st.session_state.grades[grade] += 1
    st.success("Оценката е записана!")

st.divider()

st.subheader("📊 Резултати")

grades_df = pd.DataFrame.from_dict(
    st.session_state.grades,
    orient="index",
    columns=["Брой"]
)

st.bar_chart(grades_df)
