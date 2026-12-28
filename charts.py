import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="deep")

def create_all_charts(df):
    charts = []

    # 1. Pie chart
    fig, ax = plt.subplots(figsize=(7, 4))
    counts = df["Gender"].value_counts()
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("1. Student Distribution by Gender")
    charts.append(fig)

    # 2. Histogram
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.histplot(data=df, x="Exam_Score", bins=20, kde=True, ax=ax)
    ax.set_title("2. Exam Score Frequency")
    ax.set_xlabel("Exam Score"); ax.set_ylabel("Number of Students")
    charts.append(fig)

    # 3. Line chart (ordered study-hours trend; dataset has no date column)
    fig, ax = plt.subplots(figsize=(7, 4))
    trend = df.groupby("Hours_Studied", as_index=False)["Exam_Score"].mean().sort_values("Hours_Studied")
    sns.lineplot(data=trend, x="Hours_Studied", y="Exam_Score", marker="o", ax=ax)
    ax.set_title("3. Average Exam Score by Study Hours")
    ax.set_xlabel("Hours Studied"); ax.set_ylabel("Average Exam Score")
    charts.append(fig)

    # 4. Bar chart
    fig, ax = plt.subplots(figsize=(7, 4))
    order = df.groupby("School_Type")["Exam_Score"].mean().sort_values().index
    sns.barplot(data=df, x="School_Type", y="Exam_Score", order=order, errorbar=None, ax=ax)
    ax.set_title("4. Average Exam Score by School Type")
    ax.set_xlabel("School Type"); ax.set_ylabel("Average Exam Score")
    charts.append(fig)

    # 5. Scatter plot
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.scatterplot(data=df, x="Attendance", y="Exam_Score", hue="School_Type", alpha=.65, ax=ax)
    ax.set_title("5. Attendance vs Exam Score")
    ax.set_xlabel("Attendance (%)"); ax.set_ylabel("Exam Score")
    charts.append(fig)

    # 6. Box plot
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.boxplot(data=df, x="School_Type", y="Exam_Score", ax=ax)
    ax.set_title("6. Exam Score Spread by School Type")
    ax.set_xlabel("School Type"); ax.set_ylabel("Exam Score")
    charts.append(fig)

    # 7. Heatmap
    fig, ax = plt.subplots(figsize=(7, 5))
    corr = df.select_dtypes(include="number").corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
    ax.set_title("7. Numerical Feature Correlation Heatmap")
    charts.append(fig)

    # 8. Area chart
    fig, ax = plt.subplots(figsize=(7, 4))
    area = df.groupby("Hours_Studied")["Exam_Score"].mean().sort_index()
    ax.fill_between(area.index, area.values, alpha=.35)
    ax.plot(area.index, area.values, marker="o")
    ax.set_title("8. Area Chart: Average Score Across Study Hours")
    ax.set_xlabel("Hours Studied"); ax.set_ylabel("Average Exam Score")
    charts.append(fig)

    # 9. Count plot
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.countplot(data=df, x="Motivation_Level", order=["Low","Medium","High"], ax=ax)
    ax.set_title("9. Student Count by Motivation Level")
    ax.set_xlabel("Motivation Level"); ax.set_ylabel("Number of Students")
    charts.append(fig)

    # 10. Violin plot
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.violinplot(data=df, x="Gender", y="Exam_Score", ax=ax, inner="quartile")
    ax.set_title("10. Exam Score Distribution by Gender")
    ax.set_xlabel("Gender"); ax.set_ylabel("Exam Score")
    charts.append(fig)

    for fig in charts:
        fig.tight_layout()
    return charts
