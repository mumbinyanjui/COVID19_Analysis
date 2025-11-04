# 🧠 COVID-19 Research Analysis and Visualization using CORD-19 Metadata

## 📘 Overview

This project explores the **CORD-19 dataset**, focusing on analyzing metadata from COVID-19-related research papers.  
The goal is to clean, analyze, and visualize the data — and finally build a **Streamlit web application** to present interactive insights.  
The project is divided into four major parts: **Data Loading**, **Data Cleaning**, **Data Analysis**, and **Streamlit App Development**.

---

## 🧩 Part 1: Data Loading and Basic Exploration

### Objective
Load the `metadata.csv` file, understand its structure, and perform basic data exploration.

### Steps
1. **Download and Load Data**
   - Download only the `metadata.csv` file from the [CORD-19 Dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).
   - Load the file into a Pandas DataFrame.

2. **Explore the Dataset**
   - View the first few rows to understand the structure.
   - Check the DataFrame dimensions (rows and columns).
   - Identify data types for each column.
   - Check for missing values in key columns.
   - Generate summary statistics for numerical columns.

### Outcome
A clear understanding of the dataset’s structure and data quality before cleaning.

---

## 🧹 Part 2: Data Cleaning and Preparation

### Objective
Handle missing data, convert data types, and create new features for further analysis.

### Steps
1. **Handle Missing Data**
   - Identify columns with a large percentage of missing values.
   - Decide whether to remove or fill missing values.
   - Create a cleaned version of the dataset.

2. **Prepare Data for Analysis**
   - Convert date columns to datetime format.
   - Extract the year from publication dates for time-based analysis.
   - Create new columns such as abstract or title word counts to support deeper analysis.

### Outcome
A cleaned, structured dataset ready for analysis and visualization.

---

## 📊 Part 3: Data Analysis and Visualization

### Objective
Analyze publication trends, journal activity, and word usage patterns, then visualize them effectively.

### Steps
1. **Perform Basic Analysis**
   - Count papers published per year.
   - Identify top journals publishing COVID-19 research.
   - Find the most frequent words in paper titles.

2. **Create Visualizations**
   - **Line Chart:** Number of publications over time.
   - **Bar Chart:** Top publishing journals.
   - **Word Cloud:** Common words appearing in paper titles.
   - **Histogram or Pie Chart:** Distribution of paper counts by source.

### Outcome
A visual understanding of research trends and key publishing entities within the COVID-19 research landscape.

---

## 🌐 Part 4: Streamlit Application

### Objective
Build an interactive Streamlit app to display findings and enable user interaction with the dataset.

### Features
- **Title and Description:** Introduce the dataset and objectives.
- **Interactive Widgets:** Include dropdowns, sliders, or checkboxes for dynamic exploration.
- **Visualizations:** Display all generated charts and word clouds interactively.
- **Data Preview:** Show a sample of the dataset for user reference.

### Example Layout
- **Sidebar:** Filters for year, journal, and keywords.
- **Main Area:**
  - Title and introduction.
  - Publication trends over time.
  - Top journals chart.
  - Word cloud of common terms.
  - Table sample of metadata.

### Outcome
A functional, interactive web application allowing users to explore the COVID-19 research landscape visually.

---

## 🗂️ Dataset Source

- **Dataset:** [CORD-19 Research Challenge (Kaggle)](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
- **File Used:** `metadata.csv`

---

## 🧠 Learnings and Reflection

- Gained experience in handling **large real-world datasets**.
- Improved skills in **data cleaning, feature creation, and visualization**.
- Learned how to build an **interactive dashboard using Streamlit**.
- Understood the process of **turning data into actionable insights**.

---

## 🚀 Future Improvements

- Integrate more files from the CORD-19 dataset for deeper analysis.
- Add NLP-based topic modeling for abstracts.
- Deploy the Streamlit app publicly using Streamlit Cloud or Heroku.

---

## 📅 Estimated Time Breakdown

| Part | Task Description | Time Estimate |
|------|------------------|---------------|
| 1 | Data Loading & Exploration | 2–3 hours |
| 2 | Data Cleaning & Preparation | 2–3 hours |
| 3 | Data Analysis & Visualization | 3–4 hours |
| 4 | Streamlit App Development | 2–3 hours |

---

## ✨ Final Deliverables

- Cleaned **metadata.csv** dataset  
- Jupyter Notebook with analysis and visualizations  
- Fully functional **Streamlit web app**  
- This **README.md** documenting the project steps and process  

---

**Author:** *Carol Nyanjui*  
**Course:** *Data Science & Analytics*  
**Project Title:** *CORD-19 Metadata Analysis and Visualization*  
**Year:** 2025
