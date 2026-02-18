# 💤 Sleep Cycle Analysis — Exploratory Data Analysis (EDA)

## 📌 Project Overview

This project performs **Exploratory Data Analysis (EDA)** on a sleep health dataset to understand how different lifestyle and demographic factors affect **Sleep Quality**.

The analysis investigates relationships between:

* Age
* Gender
* Physical Activity Level
* Bedtime habits
* Sleep Disorders

The goal is to extract meaningful insights that can help understand patterns influencing sleep quality.

---

## 📂 Dataset Information

Dataset Name: **Health Sleep Statistics**

The dataset contains information about individuals including:

* User ID
* Age
* Gender
* Physical Activity Level
* Bedtime
* Sleep Disorders
* Sleep Quality

---

## 🛠️ Technologies Used

* Python 🐍
* NumPy
* Pandas
* Matplotlib
* Seaborn

---

## 📊 Steps Performed

### 1️⃣ Data Loading

* Imported dataset using Pandas
* Displayed dataset structure and columns

### 2️⃣ Data Cleaning

* Checked missing values
* Checked duplicate records
* Dropped unnecessary column (`User ID`)

### 3️⃣ Data Exploration

* Correlation analysis between Age and Sleep Quality
* Feature encoding for Physical Activity Level
* Group-based comparisons

### 4️⃣ Data Visualization

Visualizations created:

* Scatter Plot → Age vs Sleep Quality
* Bar Plot → Gender vs Sleep Quality
* Bar Plot → Physical Activity Level vs Sleep Quality
* Bar Plot → Gender vs Physical Activity Level
* Bar Plot → Bedtime vs Sleep Quality
* Box Plot → Sleep Disorders vs Sleep Quality
* Heatmap → Correlation between numeric variables

---

## 📈 Key Insights

Some observations from the analysis:

* Sleep quality shows variation across different age groups.
* Higher physical activity is generally associated with better sleep quality.
* Individuals with sleep disorders tend to have lower sleep quality.
* Bedtime habits appear to influence sleep outcomes.
* Gender differences in sleep quality are relatively small.

---

## 📷 Sample Visualizations

Examples of plots generated:

* Correlation Heatmap
* Sleep Disorder Impact Boxplot
* Physical Activity vs Sleep Quality

*(Add screenshots here after uploading project images)*

---

## 🚀 How to Run This Project

1. Clone the repository

```bash
git clone https://github.com/vaibhavchandrasati6-lab/sleep-cycle-analysis.git
```

2. Install dependencies

```bash
pip install pandas numpy matplotlib seaborn
```

3. Run the script

```bash
python sleep_analysis.py
```

---

## 🎯 Learning Outcomes

Through this project I learned:

* Data cleaning and preprocessing
* Exploratory data analysis workflow
* Data visualization techniques
* Correlation analysis
* Feature encoding

---

## 📌 Future Improvements

* Statistical testing for stronger conclusions
* Machine learning model to predict sleep quality
* Interactive dashboard (Plotly / Power BI)

---

## 👨‍💻 Author

**Vaibhav Chandra Sati**


Aspiring Data Scientist | Python Enthusiast

---

## ⭐ If You Like This Project

Please consider giving it a star ⭐ on GitHub!