24JR1A05J5-S.ISAAC-WEEK-3_SMART_ANALYTICS_TOOL_ASSIGNMENT

# Week 3 — Smart Analytics Tool

## 📌 Overview

This project is part of the AIML Internship Week 3 Assignment. It demonstrates a Smart Analytics Tool developed using Streamlit, Pandas, and Plotly. The application allows users to upload CSV datasets and perform automated data analysis, visualization, statistical summaries, correlation analysis, outlier detection, and dataset download.

---

## 📁 Repository Structure

Smart-Analytics-Tool/

│

├── app.py → Streamlit Dashboard Application

├── student_analytics.csv → Dataset

├── requirements.txt → Required Libraries

├── README.md → Project Documentation

└── screenshots/

    ├── preview.png → Dataset Preview

    ├── summary.png → Missing Values & Statistics

    ├── charts.png → Visualizations

    ├── analytics.png → Heatmap & Outlier Detection

    └── download.png → Download Dataset Feature

---

## 📊 Dataset

**File:** student_analytics.csv

| Column      | Type    | Description           |
| ----------- | ------- | --------------------- |
| Student_ID  | Integer | Student Identifier    |
| Study_Hours | Integer | Hours studied per day |
| Attendance  | Integer | Attendance Percentage |
| Assignments | Integer | Assignments Completed |
| Marks       | Integer | Student Marks         |
| Projects    | Integer | Projects Completed    |

### Dataset Summary

* Total Records: 20
* Total Features: 6
* Numeric Columns: 6
* Dataset Type: Student Performance Analytics

---

## 🎯 Assignment Parts Completed

| Part    | Topic                           | Status |
| ------- | ------------------------------- | ------ |
| Part 1  | CSV Upload                      | ✅      |
| Part 2  | Dataset Preview                 | ✅      |
| Part 3  | Missing Value Analysis          | ✅      |
| Part 4  | Statistical Summary             | ✅      |
| Part 5  | Histogram Visualization         | ✅      |
| Part 6  | Scatter Plot Visualization      | ✅      |
| Part 7  | Bar Chart Visualization         | ✅      |
| Part 8  | Correlation Heatmap             | ✅      |
| Part 9  | Outlier Detection               | ✅      |
| Part 10 | Download Dataset Feature        | ✅      |
| Bonus   | Interactive Streamlit Dashboard | ✅      |

---

## 📄 Dataset Preview

The Smart Analytics Tool allows users to upload any CSV dataset and instantly preview the first five records.

Features include:

* CSV File Upload
* Dataset Preview
* Interactive Analysis
* Dynamic Column Selection

---

## 🔍 Missing Value Analysis

The application automatically identifies missing values in every column.

Benefits:

* Detects incomplete data
* Improves data quality
* Supports preprocessing decisions

---

## 📈 Statistical Summary

The tool generates descriptive statistics including:

* Count
* Mean
* Standard Deviation
* Minimum Value
* Maximum Value
* Quartiles (25%, 50%, 75%)

---

## 📊 Data Visualizations

### Visualization 1: Histogram

Displays the frequency distribution of selected numerical columns.

### Visualization 2: Scatter Plot

Shows relationships between two selected numerical columns.

### Visualization 3: Bar Chart

Visualizes numerical values using interactive bar charts.

### Visualization 4: Correlation Heatmap

Displays correlations among numerical variables.

### Visualization 5: Outlier Detection

Identifies unusual data points using the IQR method.

---

## 🔥 Advanced Analytics

### Correlation Analysis

The heatmap helps users understand relationships between variables.

### Outlier Detection

Outliers are detected using:

* Q1 (25th Percentile)
* Q3 (75th Percentile)
* Interquartile Range (IQR)

Formula Used:

IQR = Q3 − Q1

Lower Bound = Q1 − 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

---

## 💡 Key Benefits

* Easy CSV Upload
* Automatic Data Analysis
* Interactive Visualizations
* Correlation Analysis
* Outlier Detection
* Download Processed Dataset

---

## 🚀 How to Run

### Step 1: Install Libraries

pip install streamlit plotly

### Step 2: Upload Dataset

Upload student_analytics.csv into Google Colab.

### Step 3: Create Streamlit Application

Run the app.py code provided in the notebook.

### Step 4: Launch Dashboard

streamlit run app.py

### Step 5: Create Public URL

Use LocalTunnel:

npx localtunnel --port 8501

### Step 6: Open Dashboard

Open the generated URL and explore the dashboard.

---

## 📸 Screenshots Required

### Screenshot 1

Dataset Preview

* Uploaded Dataset
* First Five Records

File Name:

preview.png

### Screenshot 2

Missing Value Analysis

* Null Values Table

Statistical Summary

* Mean
* Median
* Standard Deviation

File Name:

summary.png

### Screenshot 3

Visualizations

* Histogram
* Scatter Plot
* Bar Chart

File Name:

charts.png

### Screenshot 4

Advanced Analytics

* Correlation Heatmap
* Outlier Detection

File Name:

analytics.png

### Screenshot 5

Download Dataset Feature

File Name:

download.png

---

## 📦 Libraries Used

| Library   | Purpose                   |
| --------- | ------------------------- |
| pandas    | Data loading and analysis |
| streamlit | Interactive dashboard     |
| plotly    | Data visualizations       |

---

## 📋 Requirements

streamlit

pandas

plotly

---

## 👤 Author

Name: S. ISAAC

Roll Number: 24JR1A05J5

Internship: AIML Internship

Project: Smart Analytics Tool

Technology Used: Python, Pandas, Plotly, Streamlit
