import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from filters import apply_filters
from charts import create_all_charts

st.set_page_config(page_title="Student Performance Dashboard", page_icon="🎓", layout="wide")
st.title("🎓 Student Performance Analysis Dashboard")
st.write("Explore how study habits, attendance, learning resources and other factors are associated with exam scores.")

DATA_PATH = Path("data/StudentPerformanceFactors.csv")
if not DATA_PATH.exists():
    st.warning("Dataset file is missing. First run: `python download_dataset.py` in the VS Code terminal.")
    st.code("python download_dataset.py\nstreamlit run app.py", language="bash")
    st.info("Before final submission, confirm this dataset with your instructor and verify the source/license in README.md.")
    st.stop()

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    return df

raw_df = load_data(DATA_PATH)
df = raw_df.copy()
st.sidebar.header("Dashboard Filters")
filtered = apply_filters(df)
st.sidebar.caption(f"Showing {len(filtered):,} of {len(df):,} records")

if filtered.empty:
    st.warning("No records match these filters. Change or reset the filters.")
    st.stop()

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Students", f"{len(filtered):,}")
c2.metric("Average Exam Score", f"{filtered['Exam_Score'].mean():.1f}")
c3.metric("Average Attendance", f"{filtered['Attendance'].mean():.1f}%")
c4.metric("Average Study Hours", f"{filtered['Hours_Studied'].mean():.1f}")

st.subheader("Explore the data")
st.caption("All charts below use the same filtered dataset and update together when filters change.")
charts = create_all_charts(filtered)
for i in range(0, len(charts), 2):
    left, right = st.columns(2)
    with left:
        st.pyplot(charts[i], use_container_width=True)
        plt.close(charts[i])
    if i+1 < len(charts):
        with right:
            st.pyplot(charts[i+1], use_container_width=True)
            plt.close(charts[i+1])

with st.expander("View filtered data"):
    st.dataframe(filtered, use_container_width=True)
    st.download_button("Download filtered CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_students.csv", "text/csv")

st.subheader("Data quality")
missing = raw_df.isna().sum()
st.write(f"Original dataset: **{raw_df.shape[0]:,} rows** and **{raw_df.shape[1]} columns**.")
st.write(f"Missing cells before cleaning: **{int(missing.sum())}**.")
