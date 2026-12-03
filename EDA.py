import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import mysql.connector
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load cleaned datasets
df1 = pd.read_csv("emergencyresponse_cleaned.csv")
df2 = pd.read_csv("roadaccidents_cleaned.csv")
df3 = pd.read_csv("pedestriansafety_cleaned.csv")
df4 = pd.read_csv("transportsafety_cleaned.csv")

# Standardize date format
df1['Date'] = pd.to_datetime(df1['Date'], format='%d-%m-%Y')
df2['Date'] = pd.to_datetime(df2['Date'], format='%Y-%m-%d')
df3['Date'] = pd.to_datetime(df3['Date'], format='%d-%m-%Y')
df4['Date'] = pd.to_datetime(df4['Date'], format='%d-%m-%Y')

# Common columns
keys = ['Accident_ID', 'Date', 'City', 'Location_ID']

# Merge four datasets
df = pd.merge(df2, df1, on=keys,
              how='left', validate='one_to_one')

df = pd.merge(df, df3, on=keys,
              how='left', validate='one_to_one')

df = pd.merge(df, df4, on=keys,
              how='left', validate='one_to_one')

# Check merged dataset
print("===== MERGED DATASET INFORMATION =====")

print(df.head())
print("Shape:", df.shape)
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())

df.info()

# Save validated dataset
if (df.shape == (10000, 37)
    and df.isnull().sum().sum() == 0
    and df['Accident_ID'].is_unique):

    df.to_csv("combined_road_safety.csv", index=False)
    print("Dataset merged and saved successfully!")

else:
    print("Please check the merged dataset.")

    df['Date'] = pd.to_datetime(df['Date'])

print(df.head())
print(df.shape)

print("\n===== STATISTICAL ANALYSIS =====")

print(df.describe())
print(df.describe(include='object'))

"""print("\n===== KEY PERFORMANCE INDICATORS =====")

print("Total Accidents:", df['Accident_ID'].nunique())

print("Total Injuries:", df['Injuries'].sum())

print("Total Fatalities:", df['Fatalities'].sum())

print("Average Response Time:",
      round(df['Total_Response_Minutes'].mean(), 2))

print("Average Hospital Distance:",
      round(df['Hospital_Distance_km'].mean(), 2))

print("Total Cities:", df['City'].nunique())"""

"""print("\n===== UNIVARIATE ANALYSIS =====")

print("\nCity-wise Accidents:")
print(df['City'].value_counts())

print("\nAccident Severity:")
print(df['Accident_Severity'].value_counts())

print("\nAccident Causes:")
print(df['Accident_Cause'].value_counts())

print("\nVehicle Types:")
print(df['Vehicle_Type'].value_counts())

print("\nWeather Conditions:")
print(df['Weather_Condition'].value_counts())

print("\nTreatment Outcomes:")
print(df['Treatment_Outcome'].value_counts())

print("\nPedestrian Safety Risk:")
print(df['Pedestrian_Safety_Risk'].value_counts())

print("\nPublic Transport Safety Risk:")
print(df['Transit_Safety_Risk'].value_counts())"""

"""# A. Univariate Analysis
# City-wise Road Accidents — Bar Chart
plt.figure(figsize=(10, 5))

df['City'].value_counts().plot(
    kind='bar',
    color=['purple', 'skyblue', 'orange',
           'green', 'pink', 'teal'],
    edgecolor='black'
)

plt.title('City-wise Road Accidents')
plt.xlabel('City')
plt.ylabel('Total Accidents')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# City-wise Road Accidents — Bar Chart
plt.figure(figsize=(9, 6))

severity = df['Accident_Severity'].value_counts()

plt.pie(
    severity,
    autopct='%1.1f%%',
    colors=['#FF6B6B', '#FFD93D',
            '#6BCB77', '#4D96FF'],
    startangle=90
)

plt.legend(
    severity.index,
    title='Accident Severity',
    loc='center left',
    bbox_to_anchor=(1, 0.5)
)

plt.title('Accident Severity Distribution')
plt.tight_layout()
plt.show()


# Emergency Response Time — Histogram
sns.histplot(
    data=df,
    x='Total_Response_Minutes',
    bins=20,
    kde=True,
    color='darkcyan',
    edgecolor='black'
)

plt.title('Emergency Response Time Distribution')
plt.xlabel('Response Time (Minutes)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# Pedestrian Safety Risk — Count Plot
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x='Pedestrian_Safety_Risk',
    hue='Pedestrian_Safety_Risk',
    palette='Set2',
    legend=False
)

plt.title('Pedestrian Safety Risk Distribution')
plt.xlabel('Safety Risk')
plt.ylabel('Record Count')
plt.tight_layout()
plt.show()"""


"""#   Bivariate Analysis 
print("\n=========Bivariate Analysis==========")
#  Weather Condition vs Accident Severity
plt.figure(figsize=(12, 6))

sns.countplot(
    data=df,
    x='Weather_Condition',
    hue='Accident_Severity',
    palette='Set1'
)

plt.title('Weather Condition vs Accident Severity')
plt.xlabel('Weather Condition')
plt.ylabel('Accident Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Hospital Distance vs Emergency Response Time
plt.figure(figsize=(10, 5))

sns.lineplot(
    data=df,
    x='Hospital_Distance_km',
    y='Total_Response_Minutes',
    color='purple',
    linewidth=2,
    errorbar=None
)

plt.title('Hospital Distance vs Average Response Time')
plt.xlabel('Hospital Distance (km)')
plt.ylabel('Average Response Time (Minutes)')
plt.tight_layout()
plt.show()

# Scatter Plot — Pedestrian Count vs Pedestrian Injuries
plt.figure(figsize=(10, 5))

sns.scatterplot(
    data=df,
    x='Pedestrian_Count_Estimate',
    y='Pedestrian_Injury_Count',
    color='darkorange',
    alpha=0.4,
    s=25
)

plt.title('Pedestrian Count vs Pedestrian Injuries')
plt.xlabel('Estimated Pedestrian Count')
plt.ylabel('Pedestrian Injury Count')
plt.tight_layout()
plt.show()

# Box Plot — Transport Mode vs Passenger Count
plt.figure(figsize=(10, 5))

sns.boxplot(data=df,
            x='Transit_Mode',
            y='Passenger_Count_Estimate',
            color='skyblue')

plt.title('Transport Mode vs Passenger Count')
plt.xlabel('Transport Mode')
plt.ylabel('Passenger Count')
plt.xticks(rotation=45)
plt.show()"""

"""# Multivariate Analysis
# Road Accident and Emergency Response Analysis

data = df[['Injuries',
           'Ambulance_Travel_Minutes',
           'Hospital_Distance_km',
           'Total_Response_Minutes']].copy()

data.columns = ['Injuries', 'Travel Time',
                'Distance (km)', 'Response Time']

g = sns.pairplot(
    data.sample(1000, random_state=42),
    diag_kind='hist',
    height=1.8,
    plot_kws={'color': 'purple',
              'alpha': 0.4,
              's': 15},
    diag_kws={'color': 'skyblue', 'bins': 15}
)

g.fig.set_size_inches(10, 7)
g.fig.suptitle('Road Safety Pairplot', fontsize=16)
g.fig.subplots_adjust(top=0.90, bottom=0.12,
                      left=0.12, hspace=0.15,
                      wspace=0.15)

plt.show()

# Heatmap 
plt.figure(figsize=(10, 7))

corr = df[['Injuries',
           'Fatalities',
           'Hospital_Distance_km',
           'Total_Response_Minutes',
           'Pedestrian_Injury_Count',
           'Passenger_Count_Estimate']].corr()

sns.heatmap(corr, annot=True,
            cmap='coolwarm', fmt='.2f')

plt.title('Road Safety Correlation Heatmap')
plt.tight_layout()
plt.show()"""

"""# Linear Regression
# Step 1: Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


# Step 2: Load the Dataset

data = pd.read_csv('combined_road_safety.csv')


# Step 3: Prepare the Data for Modeling

X = df[['Hospital_Distance_km',
          'Weather_Condition',
          'Road_Type',
          'Accident_Severity',
          'City']]

y = df['Total_Response_Minutes']


# Step 4: Convert Categorical Values into Numerical Values

X = pd.get_dummies(X, drop_first=True, dtype=int)


# Step 5: Split Training and Testing Data

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Step 6: Train Linear Regression Model

model = LinearRegression()
model.fit(X_train, y_train)


# Step 7: Make Predictions

y_pred = model.predict(X_test)


# Step 8: Evaluate the Model

r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("===== LINEAR REGRESSION RESULTS =====")

print(f"R-squared: {r2:.4f}")
print(f"RMSE: {rmse:.2f} minutes")


# Step 9: Actual vs Predicted Graph

plt.figure(figsize=(12, 7))

plt.scatter(y_test, y_pred,
            color='#ff69b4',
            s=65,
            alpha=0.7,
            label='Predicted Values')

plt.plot(
    [min(y_test), max(y_test)],
    [min(y_test), max(y_test)],
    color='red',
    linewidth=3,
    label='Perfect Prediction Line'
)

plt.xlabel('Actual Response Time (Minutes)')
plt.ylabel('Predicted Response Time (Minutes)')
plt.title('Linear Regression - Actual vs Predicted Response Time')

plt.legend(loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()"""


# SQL Quries Analysis
import mysql.connector

# STEP 2: CONNECT TO MYSQL
# --------------------------------------------------
# Change the password to your own MySQL password.

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system"
)

cursor = connection.cursor()

# Create database
cursor.execute("CREATE DATABASE IF NOT EXISTS Roadsafedb")
cursor.execute(" use Roadsafedb")


from sqlalchemy import create_engine

username = "root"
password = "system"
host = "localhost"
port = 3306
database = "Roadsafedb"

# 1. CSV padho (apni file ka naam/path daalo)


# 2. MySQL connection
engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

# 3. Table banao aur data daalo
table_name="customer"
df.to_sql(table_name, engine, if_exists="replace", index=False)

print("Done! Rows inserted:", len(df),engine)

# ==========================================
# QUERY 1: OVERALL ROAD SAFETY KPI ANALYSIS
# ==========================================

print("\n========== 1. OVERALL ROAD SAFETY KPI ANALYSIS ==========")

cursor.execute("""
SELECT COUNT(DISTINCT Accident_ID) AS Total_Accidents,
SUM(Injuries) AS Total_Injuries,
SUM(Fatalities) AS Total_Fatalities,
ROUND(AVG(Total_Response_Minutes), 2) AS Avg_Response_Time
FROM safedata
""")

query1 = cursor.fetchall()
for row in query1:
    print(row)


# ==========================================
# QUERY 2: CITY-WISE ACCIDENT ANALYSIS
# ==========================================

print("\n========== 2. CITY-WISE ACCIDENT ANALYSIS ==========")

cursor.execute("""
SELECT City, COUNT(*) AS Total_Accidents,
SUM(Injuries) AS Total_Injuries,
SUM(Fatalities) AS Total_Fatalities
FROM safedata
GROUP BY City
ORDER BY Total_Accidents DESC
""")

query2 = cursor.fetchall()
for row in query2:
    print(row)


# ==========================================
# QUERY 3: TOP 10 ACCIDENT HOTSPOTS
# ==========================================

print("\n========== 3. TOP 10 ACCIDENT HOTSPOTS ==========")

cursor.execute("""
SELECT City, Location,
COUNT(*) AS Total_Accidents,
SUM(Fatalities) AS Total_Fatalities
FROM safedata
GROUP BY City, Location
ORDER BY Total_Accidents DESC
LIMIT 10
""")

query3 = cursor.fetchall()
for row in query3:
    print(row)


# ==========================================
# QUERY 4: TOP 5 MAJOR ACCIDENT CAUSES
# ==========================================

print("\n========== 4. TOP 5 MAJOR ACCIDENT CAUSES ==========")

cursor.execute("""
SELECT Accident_Cause,
COUNT(*) AS Total_Accidents,
SUM(Fatalities) AS Total_Fatalities
FROM safedata
GROUP BY Accident_Cause
ORDER BY Total_Accidents DESC
LIMIT 5
""")

query4 = cursor.fetchall()
for row in query4:
    print(row)


# ==========================================
# QUERY 5: YEAR-WISE ACCIDENT TREND ANALYSIS
# ==========================================

print("\n========== 5. YEAR-WISE ACCIDENT TREND ANALYSIS ==========")

cursor.execute("""
SELECT YEAR(Date) AS Accident_Year,
COUNT(*) AS Total_Accidents,
SUM(Injuries) AS Total_Injuries,
SUM(Fatalities) AS Total_Fatalities
FROM safedata
GROUP BY YEAR(Date)
ORDER BY Accident_Year
""")

query5 = cursor.fetchall()
for row in query5:
    print(row)


# ==========================================
# QUERY 6: WEATHER CONDITION VS ACCIDENT SEVERITY
# ==========================================

print("\n========== 6. WEATHER CONDITION VS ACCIDENT SEVERITY ==========")

cursor.execute("""
SELECT Weather_Condition, Accident_Severity,
COUNT(*) AS Total_Accidents
FROM safedata
GROUP BY Weather_Condition, Accident_Severity
ORDER BY Total_Accidents DESC
""")

query6 = cursor.fetchall()
for row in query6:
    print(row)


# ==========================================
# QUERY 7: CITY-WISE EMERGENCY RESPONSE ANALYSIS
# ==========================================

print("\n========== 7. CITY-WISE EMERGENCY RESPONSE ANALYSIS ==========")

cursor.execute("""
SELECT City,
ROUND(AVG(Total_Response_Minutes), 2) AS Avg_Response_Time,
MAX(Total_Response_Minutes) AS Maximum_Response_Time
FROM safedata
GROUP BY City
ORDER BY Avg_Response_Time DESC
""")



query7 = cursor.fetchall()
for row in query7:
    print(row)


# ==========================================
# QUERY 8: RESPONSE TIME VS TREATMENT OUTCOME
# ==========================================

print("\n========== 8. RESPONSE TIME VS TREATMENT OUTCOME ==========")

cursor.execute("""
SELECT Treatment_Outcome,
COUNT(*) AS Total_Records,
ROUND(AVG(Total_Response_Minutes), 2) AS Avg_Response_Time
FROM safedata
GROUP BY Treatment_Outcome
ORDER BY Avg_Response_Time DESC
""")

query8 = cursor.fetchall()
for row in query8:
    print(row)


# ==========================================
# QUERY 9: PEDESTRIAN SAFETY RISK ANALYSIS
# ==========================================

print("\n========== 9. PEDESTRIAN SAFETY RISK ANALYSIS ==========")

cursor.execute("""
SELECT Crossing_Type, Pedestrian_Safety_Risk,
SUM(Pedestrian_Injury_Count) AS Total_Pedestrian_Injuries
FROM safedata
WHERE Pedestrian_Involved = 'Yes'
GROUP BY Crossing_Type, Pedestrian_Safety_Risk
ORDER BY Total_Pedestrian_Injuries DESC
""")

query9 = cursor.fetchall()
for row in query9:
    print(row)


# ==========================================
# QUERY 10: PUBLIC TRANSPORT SAFETY RISK ANALYSIS
# ==========================================

print("\n========== 10. PUBLIC TRANSPORT SAFETY RISK ANALYSIS ==========")

cursor.execute("""
SELECT Transit_Mode, Transit_Safety_Risk,
COUNT(*) AS Total_Incidents
FROM safedata
WHERE Public_Transport_Involved = 'Yes'
GROUP BY Transit_Mode, Transit_Safety_Risk
ORDER BY Total_Incidents DESC
""")

query10 = cursor.fetchall()
for row in query10:
    print(row)




