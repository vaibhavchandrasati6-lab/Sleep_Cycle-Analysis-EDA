# Importing required libraries for data analysis and visualization
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the dataset
df = pd.read_csv('Health_Sleep_Statistics.csv', encoding_errors='ignore')

# Display first 5 rows of dataset
print(df.head())

# Display column names
print(df.columns)

# Display dataset information (data types, non-null counts)
print(df.info())

# Checking for missing values in each column
print(df.isnull().sum())

# Checking for duplicate rows
print(df.duplicated().sum())

# Dropping unnecessary column (User ID)
drop_col = df.drop('User ID', axis=1, inplace=True)

# -----------------------------
# Correlation between Age and Sleep Quality
# -----------------------------
age_sleep_quality_corr = df[['Age', 'Sleep Quality']].corr()

# Printing correlation of Age with Sleep Quality
print(age_sleep_quality_corr['Age'])

# -----------------------------
# Scatter Plot: Age vs Sleep Quality
# -----------------------------
plt.figure(figsize=(10,5))
sns.scatterplot(x='Age', y='Sleep Quality', data=df)
plt.title('Age v/s Sleep Analysis')
plt.show()

# -----------------------------
# Bar Plot: Gender vs Sleep Quality
# -----------------------------
plt.figure(figsize=(10,5))
a = sns.barplot(x='Gender', y='Sleep Quality', palette=['blue','yellow'], data=df)

# Adding labels on bars
for bars in a.containers:
    a.bar_label(bars)

plt.title('Gender v/s Sleep Analysis')
plt.show()

# -----------------------------
# Bar Plot: Physical Activity Level vs Sleep Quality
# -----------------------------
plt.figure(figsize=(10,5))
a = sns.barplot(x='Physical Activity Level', y='Sleep Quality',
                palette=['blue','yellow','green'], data=df)

for bars in a.containers:
    a.bar_label(bars)

plt.title('Physical Activity v/s Sleep Analysis')
plt.show()

# -----------------------------
# Encoding Physical Activity Level (Categorical → Numeric)
# low = 1, medium = 2, high = 3
# -----------------------------
custom_codes = {'low':1, 'medium':2, 'high':3}
df['Physical Activity Level'] = df['Physical Activity Level'].map(custom_codes)

# -----------------------------
# Bar Plot: Gender vs Physical Activity Level
# -----------------------------
plt.figure(figsize=(10,5))
a = sns.barplot(x='Gender', y='Physical Activity Level',
                palette=['blue','yellow','green'], data=df)

for bars in a.containers:
    a.bar_label(bars)

plt.title('Physical Activity Level in Males and Females')
plt.show()

# -----------------------------
# Bar Plot: Bedtime vs Sleep Quality
# -----------------------------
plt.figure(figsize=(10,5))
a = sns.barplot(x='Bedtime', y='Sleep Quality',
                palette=['blue','yellow','green'], data=df)

for bars in a.containers:
    a.bar_label(bars)

plt.title('Going to Bed v/s Sleep Quality Analysis')
plt.show()

# -----------------------------
# Box Plot: Sleep Disorders vs Sleep Quality
# -----------------------------
plt.figure(figsize=(10,5))
sns.boxplot(x='Sleep Disorders', y='Sleep Quality', data=df)
plt.title('Sleep Disorders v/s Sleep Quality Analysis')
plt.show()

# -----------------------------
# Correlation Heatmap of all numeric features
# -----------------------------
numeric_features = df.select_dtypes(include=['int64','float64'])

plt.figure(figsize=(10,5))
sns.heatmap(numeric_features.corr())
plt.title('Analysis of different features')
plt.show()
