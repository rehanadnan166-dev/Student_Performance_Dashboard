import streamlit as st
import pandas as pd

def apply_filters(df):
    data = df.copy()

    st.sidebar.markdown("### 1. Category Filter")
    school_types = sorted(data["School_Type"].dropna().unique().tolist())
    selected_school = st.sidebar.selectbox("School type", ["All"] + school_types)
    if selected_school != "All":
        data = data[data["School_Type"] == selected_school]

    st.sidebar.markdown("### 2. Numerical Range Filter")
    min_score = int(data["Exam_Score"].min())
    max_score = int(data["Exam_Score"].max())
    score_range = st.sidebar.slider("Exam score range", min_score, max_score, (min_score, max_score))
    data = data[data["Exam_Score"].between(score_range[0], score_range[1])]

    if data.empty:
        return data

    st.sidebar.markdown("### 3. Multi-select Filter")
    genders = sorted(data["Gender"].dropna().unique().tolist())
    selected_genders = st.sidebar.multiselect("Gender", genders, default=genders)
    if selected_genders:
        data = data[data["Gender"].isin(selected_genders)]
    else:
        return data.iloc[0:0]

    if data.empty:
        return data

    st.sidebar.markdown("### 4. Attendance Range")
    a_min, a_max = int(data["Attendance"].min()), int(data["Attendance"].max())
    attendance = st.sidebar.slider("Attendance (%)", a_min, a_max, (a_min, a_max))
    data = data[data["Attendance"].between(attendance[0], attendance[1])]

    if data.empty:
        return data

    st.sidebar.markdown("### 5. Search / Text Filter")
    keyword = st.sidebar.text_input("Search category values", placeholder="e.g. High, Public, Positive")
    if keyword.strip():
        mask = data.select_dtypes(include="object").apply(
            lambda col: col.str.contains(keyword, case=False, na=False)
        ).any(axis=1)
        data = data[mask]

    st.sidebar.markdown("### 6. Reset / Clear Filters")
    if st.sidebar.button("Reset all filters"):
        st.rerun()

    return data
