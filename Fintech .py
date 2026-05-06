#!/usr/bin/env python
# coding: utf-8

# In[5]:


# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Library Imported successfully")

# Load dataset (replace with your file name)
df = pd.read_excel(r"C:\Users\HP\Downloads\Worksheet in FinTech-Python-Lab_1.xlsx")

# -------------------------------
# 1. Understand Dataset Structure
# -------------------------------
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nColumn Names:")
print(df.columns)


# -------------------------------
# 2. Handle Missing Values
# -------------------------------
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values (numeric with mean)
df.fillna(df.mean(numeric_only=True), inplace=True)

# Drop rows if still missing values exist
df.dropna(inplace=True)


# -------------------------------
# 3. Detect Outliers
# -------------------------------
# Using IQR Method
for col in df.select_dtypes(include=np.number).columns:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    # Remove outliers
    df = df[(df[col] >= lower) & (df[col] <= upper)]


# -------------------------------
# 4. Visualization (Optional but useful)
# -------------------------------
df.hist(figsize=(10, 8))
plt.show()

print("\nFinal Cleaned Data:")
print(df.head())


# In[6]:


# Import libraries
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# -------------------------------
# Dataset (given in question)
# -------------------------------
X = np.array([30,40,50,60,70,80,90,100,110,120]).reshape(-1,1)
y = np.array([10,12,15,18,20,25,28,30,35,40])

# -------------------------------
# Create model
# -------------------------------
model = LinearRegression()

# Train model
model.fit(X, y)

# -------------------------------
# Prediction
# -------------------------------
income = np.array([[85]])   # example input
predicted_spend = model.predict(income)

print("Predicted Spend for income 85k:", predicted_spend[0])

# -------------------------------
# Model Equation
# -------------------------------
print("Slope (m):", model.coef_[0])
print("Intercept (b):", model.intercept_)

# -------------------------------
# Visualization
# -------------------------------
plt.scatter(X, y)               # actual data
plt.plot(X, model.predict(X))   # regression line
plt.xlabel("Annual Income (k$)")
plt.ylabel("Annual Spend (k$)")
plt.title("Simple Linear Regression")
plt.show()


# In[7]:


# Import libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# -------------------------------
# Dataset (given in question)
# -------------------------------
X = np.array([30,40,50,60,70,80,90,100,110,120]).reshape(-1,1)
y = np.array([10,12,15,18,20,25,28,30,35,40])

# -------------------------------
# Create and train model
# -------------------------------
model = LinearRegression()
model.fit(X, y)

# -------------------------------
# Model parameters
# -------------------------------
slope = model.coef_[0]
intercept = model.intercept_

print("Slope (m):", slope)
print("Intercept (b):", intercept)

# -------------------------------
# Predictions
# -------------------------------
test_values = np.array([85, 90, 60]).reshape(-1,1)
predictions = model.predict(test_values)

for i, val in enumerate(test_values):
    print(f"Predicted spend for {val[0]}k income: {predictions[i]:.2f}k")

# -------------------------------
# Visualization
# -------------------------------
plt.scatter(X, y)                      # actual data
plt.plot(X, model.predict(X))          # regression line
plt.scatter(test_values, predictions)  # predicted points

plt.xlabel("Annual Income (k$)")
plt.ylabel("Annual Spend (k$)")
plt.title("Income vs Credit Card Spend")
plt.show()


# In[9]:


# Import libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# -------------------------------
# Dataset (given)
# -------------------------------
income = [15, 20, 25, 30, 40, 50, 60, 70, 80, 90]
spending = [10, 15, 20, 25, 30, 40, 50, 60, 70, 80]

# Combine into dataset
X = np.array(list(zip(income, spending)))

# -------------------------------
# Elbow Method
# -------------------------------
wcss = []

for i in range(1, 6):
    kmeans = KMeans(n_clusters=i, random_state=0)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

# Plot Elbow graph
plt.plot(range(1, 6), wcss)
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.title("Elbow Method")
plt.show()

# -------------------------------
# Apply K-Means (K = 3)
# -------------------------------
kmeans = KMeans(n_clusters=3, random_state=0)
labels = kmeans.fit_predict(X)

# Cluster centers
centers = kmeans.cluster_centers_

# -------------------------------
# Print Output
# -------------------------------
print("Income  Spending  Cluster")
for i in range(len(X)):
    print(X[i][0], "     ", X[i][1], "      ", labels[i])

print("\nCluster Centers:")
for i, c in enumerate(centers):
    print(f"Cluster {i} → {c}")

# -------------------------------
# Visualization
# -------------------------------
plt.scatter(X[:,0], X[:,1], c=labels)
plt.scatter(centers[:,0], centers[:,1], marker='X', s=200)

plt.xlabel("Income")
plt.ylabel("Spending")
plt.title("Customer Segments")
plt.show()


# In[14]:


def find_max_value(numbers):
    if not numbers:
        return None

    max_value = numbers[0]

    for num in numbers[1:]:
        if num > max_value:
            max_value = num

    return max_value


nums = [10, 45, 23, 67, 80]
result = find_max_value(nums)

if result is None:
    print("List is empty.")
else:
    print("Maximum value:", result)


# In[16]:


def count_frequency(elements):
    freq = {}

    for item in elements:
        if item in freq:
            freq[item] += 1
        else:
            freq[item] = 1

    return freq


data = ["apple", "banana", "apple", "orange", "banana", "apple", "apple", "banana"]
result = count_frequency(data)

print("Frequency of elements:")
for key, value in result.items():
    print(f"{key}: {value}")


# In[ ]:




