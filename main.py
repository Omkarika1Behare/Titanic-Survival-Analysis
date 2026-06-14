import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Load Titanc Dataset
df=pd.read_csv("train.csv")

#Understanding the code
print(df.shape)
print(df.columns)
print(df.info())

#Missing Values
print(df.isnull().sum())

#Fill the missing values 
df["Age"]=df["Age"].fillna(df["Age"].median())

#Survial count
print(df["Survived"].value_counts())
sns.countplot(x="Survived",data=df)
plt.title("Survival Count")
plt.show()

#Male vs Female Survival
sns.countplot(x="Sex",hue="Survived",data=df)
plt.title("Male VS Female Survival")
plt.show()

#Passenger Class Survival
sns.countplot(x="Pclass",hue="Survived",data=df)
plt.title("Passenger Class Survival")
plt.show()

#Age distribution
plt.hist(df["Age"],bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of passengers")
plt.show()

#Fare distribution
plt.hist(df["Fare"],bins=20)
plt.title("Fare Distribution")
plt.xlabel("Fare")
plt.ylabel("Number of passengers")
plt.show()

#Survival rate by class
survival_rate=df.groupby("Pclass")["Survived"].mean()
print(survival_rate)
survival_rate.plot(kind="bar")
plt.title("Survival Rate by Passenger class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.show()

#Correlation Heatmap
numeric_df=df.select_dtypes(include="number")
sns.heatmap(numeric_df.corr(),annot=True)
plt.title("Correlation Heatmap")
plt.show()

##Survival rate by age group
#Create age groups
df["AgeGroup"]=pd.cut(df["Age"],bins=[0,12,20,40,60,100],labels=["Child","Teen","Adult","Middle-Age","Senior"])
print(df["AgeGroup"].head())
age_survival=df.groupby("AgeGroup")["Survived"].mean()
print(age_survival)
age_survival.plot(kind="bar")
plt.title("Survival Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Survival Rate")
plt.show()

#Survival by gender and Passenger class
sns.barplot(x="Pclass",y="Survived",hue="Sex",data=df)
plt.title("Survival Rate by Gender and Passenger Class")
plt.show()

#Survival by Gender 
gender_survival=df.groupby("Sex")["Survived"].mean()
print(gender_survival)
gender_survival.plot(kind="bar")
plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.show()
