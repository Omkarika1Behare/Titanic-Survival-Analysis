# Titanic Survival Analysis

## Project Overview

This project performs Exploratory Data Analysis (EDA) on the famous Titanic dataset using Python.

The objective is to analyze passenger information and identify the factors that influenced survival during the Titanic disaster.

The analysis focuses on relationships between survival and various passenger attributes such as gender, passenger class, age, fare, and family information.


## Objectives

- Analyze survival distribution among passengers.
- Study the impact of gender on survival.
- Study the impact of passenger class on survival.
- Analyze age distribution of passengers.
- Analyze fare distribution.
- Calculate survival rates for different groups.
- Identify relationships between variables using correlation analysis.
- Perform feature engineering using age groups.
- Generate insights from data visualizations.


## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- VS Code


## Dataset

Dataset: Titanic - Machine Learning from Disaster

Main file used:
"train.csv"

Dataset contains information such as:

- Passenger ID
- Survival Status
- Passenger Class
- Name
- Gender
- Age
- Fare
- Family Information
- Embarkation Details


## Analysis Performed

### 1. Data Loading and Inspection

- Loaded Titanic dataset using Pandas.
- Examined dataset structure.
- Checked rows, columns, and data types.

### 2. Missing Value Handling

- Identified missing values.
- Filled missing values in the Age column using the median.

### 3. Survival Count Analysis

- Calculated total survivors and non-survivors.
- Visualized survival distribution using count plots.

### 4. Gender-Based Survival Analysis

- Compared survival rates between male and female passengers.
- Calculated survival percentages by gender.

### 5. Passenger Class Analysis

- Compared survival across passenger classes.
- Calculated survival rates for First, Second, and Third Class passengers.

### 6. Age Distribution Analysis

- Studied age distribution using histograms.
- Identified dominant age groups among passengers.

### 7. Fare Distribution Analysis

- Examined ticket fare distribution.
- Investigated passenger economic differences.

### 8. Correlation Analysis

- Generated a correlation heatmap.
- Identified variables associated with survival.

### 9. Age Group Survival Analysis

- Created age categories using feature engineering.
- Compared survival rates across age groups.

### 10. Gender and Class Combined Analysis

- Analyzed survival rates using both gender and passenger class.
- Performed multi-variable analysis.


## Key Findings

### Survival Statistics

- Total Passengers: 891
- Survivors: 342
- Non-Survivors: 549

### Gender Insights

- Female survival rate was approximately 75%.
- Male survival rate was approximately 20%.
- Females had significantly higher chances of survival.

### Passenger Class Insights

- First Class passengers had the highest survival rate.
- Third Class passengers had the lowest survival rate.
- Passenger class strongly influenced survival outcomes.

### Age Insights

- Most passengers were young adults.
- The 20–25 age group had the highest passenger count.
- Children had the highest survival rate.
- Seniors had the lowest survival rate.

### Fare Insights

- Most passengers paid relatively low fares.
- Higher fares were associated with higher survival rates.

### Correlation Insights

- Passenger Class and Fare showed strong relationships.
- Survival was influenced by Passenger Class and Fare.
- Passenger Class had a negative correlation with survival.


## Visualizations

The project includes the following visualizations:

- Survival Count
- Male vs Female Survival
- Passenger Class Survival
- Age Distribution
- Fare Distribution
- Survival Rate by Passenger Class
- Correlation Heatmap
- Survival Rate by Age Group
- Survival by Gender and Passenger Class
- Survival Rate by Gender


##  Project Structure

Titanic_Survival_Analysis/
│
├── main.py
├── train.csv
├── README.md
├── requirements.txt
└── screenshots/


##  Skills Demonstrated

- Data Cleaning
- Missing Value Handling
- Exploratory Data Analysis (EDA)
- Data Visualization
- Correlation Analysis
- Feature Engineering
- GroupBy Operations
- Statistical Analysis
- Insight Generation


##  Future Improvements

- Build a Machine Learning model to predict passenger survival.
- Compare multiple classification algorithms.
- Perform feature selection and model evaluation.
- Create an interactive dashboard using Power BI or Streamlit.


## Conclusion

This project demonstrates how Exploratory Data Analysis can be used to uncover patterns and relationships within historical data. The analysis revealed that gender, passenger class, age, and fare were important factors influencing survival during the Titanic disaster.