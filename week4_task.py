import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Read the file
df = pd.read_excel("Sample_data.xlsx")

# Step 2: Check the data
print(df.head())
print(df.shape)
print(df.isnull().sum())
print(df.duplicated().sum())

# Step 3: Handle missing values
df["Discount Band"] = df["Discount Band"].fillna("No Discount")

# Step 4: Filter rows
df = df[df[" Sales"] > 0]

# Step 5: Create new columns
df["Profit Margin"] = (df["Profit"] / df[" Sales"]) * 100
df["Total Cost"] = df["COGS"] + df["Discounts"]

# Step 6: Check again after cleaning
print(df.head())
print(df.shape)
print(df.isnull().sum())

# Step 7: Save cleaned file
df.to_excel("Cleaned_Sample_data.xlsx", index=False)
print("Cleaned file saved")

# Step 8: Make chart
plt.figure()
sns.barplot(x="Product", y=" Sales", data=df)
plt.title("Sales by Product")
plt.show()

