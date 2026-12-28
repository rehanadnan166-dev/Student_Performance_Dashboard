# Student Performance Analysis Dashboard

## Project overview
An interactive dashboard to explore how study habits, attendance, school context and other factors are associated with student exam scores.

## Dataset
Candidate dataset: **Student Performance Factors** (6,607 records and 20 columns).
A public GitHub mirror is used by `download_dataset.py`:
https://github.com/grugg1233/StudentPerformanceFactors

**Important:** The project brief says the dataset must be confirmed with the instructor before building and the source/license must be documented. Please obtain instructor approval and verify the original dataset license before final portal submission. Do not claim a license that the source does not explicitly provide.

The dataset does not contain a date/time column. Therefore, the date-range filter and time-series charts are not applicable to this dataset. The line and area charts use study hours as an ordered sequence instead.

## Folder structure
```text
Student_Performance_Dashboard/
├── data/
│   └── StudentPerformanceFactors.csv
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── download_dataset.py
├── requirements.txt
└── README.md
```

## Setup in VS Code (Windows)
Open the project folder in VS Code, then open Terminal > New Terminal.

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python download_dataset.py
streamlit run app.py
```

If PowerShell blocks activation, use Command Prompt terminal or run:
```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe download_dataset.py
.venv\Scripts\python.exe -m streamlit run app.py
```

## Dashboard features
- KPI cards: total students, average exam score, attendance and study hours.
- Category filter: school type.
- Numerical range filter: exam score.
- Multi-select: gender.
- Additional numerical range: attendance.
- Text search: category values.
- Reset filters button.
- Ten required chart types: pie, histogram, line, bar, scatter, box, heatmap, area, count and violin.

All charts are generated from the same filtered dataframe.

## Data cleaning and EDA
The app reports missing values in the source dataset. The notebook is a starting point for data inspection and cleaning; expand it with your own observations before submission.

## Limitations
The dataset is observational and does not prove that any factor causes higher or lower exam scores. No date/time field is provided, so a true date-range filter cannot be implemented without choosing a different dataset.

## Demo checklist
1. Run the dashboard.
2. Show the KPI cards.
3. Change each filter and show charts updating.
4. Reset filters.
5. Open the filtered data table and download CSV.
6. Explain data source, cleaning, chart types and limitations.
