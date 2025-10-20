# ========================
# 📊 EV Sales Analysis with Creative Visualizations
# ========================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import squarify

# ========================
# Load and Inspect Dataset
# ========================
df = pd.read_csv('EV_Dataset.csv')

print(df.shape)
print(df.columns.nunique())
print(df.columns)
print(df.head())
print(df.tail())
print(df.Year.value_counts())
print(df.State.value_counts())
print(df.Vehicle_Class.value_counts())
print(df.Vehicle_Category.value_counts())
print(df.Vehicle_Type.value_counts())
print(df.drop(columns=['Year']).describe())

check_duplicates = df.duplicated().sum()
print("Duplicate Rows:", check_duplicates)

check_missing_values = df.isnull().sum()
print("Missing Values:\n", check_missing_values)

print(df.info())

# ========================
# Data Cleaning & Formatting
# ========================
df['Year'] = df['Year'].astype(int)
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
categorical_columns = ['Month_Name', 'State', 'Vehicle_Class','Vehicle_Category', 'Vehicle_Type']
df[categorical_columns] = df[categorical_columns].astype('category')
print(df.info())

# ========================
# Visualization Theme
# ========================
sns.set_theme(style="whitegrid")
main_palette = "viridis"     # continuous growth
cat_palette = "Set2"         # categorical
title_style = {"fontsize":14, "fontweight":"bold"}

# ========================
# Basic Sales Trends
# ========================

# Yearly Sales Trend
plt.figure(figsize=(6,4))
plt.title('Yearly Analysis of EV Sales in India', **title_style)
sns.lineplot(x='Year', y='EV_Sales_Quantity', data=df, marker='o', color='crimson')
plt.xlabel('Year')
plt.ylabel('EV Sales')
plt.grid(True, alpha=0.3)
plt.show()

# Monthly Sales Trend
plt.figure(figsize=(6,4))
plt.title('Monthly Analysis of EV Sales in India', **title_style)
sns.lineplot(x='Month_Name', y='EV_Sales_Quantity', data=df, marker='o', color='teal', estimator='sum', ci=None)
plt.xlabel('Month')
plt.ylabel('EV Sales')
plt.grid(True, alpha=0.3)
plt.show()

# State-wise Sales
plt.figure(figsize=(6,7))
plt.title('State-Wise Analysis of EV Sales', **title_style)
sns.barplot(y='State', x='EV_Sales_Quantity', data=df, palette=main_palette, dodge=False, estimator=sum, errorbar=None)
plt.xlabel('States')
plt.ylabel('EV Sales')
plt.show()

# Vehicle Class Sales
plt.figure(figsize=(15,4))
sns.barplot(x='Vehicle_Class', y='EV_Sales_Quantity', data=df, palette=cat_palette, dodge=False, estimator=sum, errorbar=None)
plt.title('Analysis by Vehicle Class', **title_style)
plt.xlabel('Vehicle Class')
plt.ylabel('EV Sales')
plt.xticks(rotation=90)
plt.show()

# Vehicle Category Sales
plt.figure(figsize=(6,4))
sns.barplot(x='Vehicle_Category', y='EV_Sales_Quantity', data=df, palette=cat_palette, dodge=False, estimator=sum, errorbar=None)
plt.title('Analysis by Vehicle Category', **title_style)
plt.xlabel('Vehicle Category')
plt.ylabel('EV Sales')
plt.show()

# Vehicle Type Sales
plt.figure(figsize=(6,4))
sns.barplot(x='Vehicle_Type', y='EV_Sales_Quantity', data=df, palette=cat_palette, dodge=False, estimator=sum, errorbar=None)
plt.title('Analysis by Vehicle Type', **title_style)
plt.xlabel('Vehicle Type')
plt.ylabel('EV Sales')
plt.xticks(rotation=90)
plt.show()

# ========================
# Additional Insights
# ========================

# Top 10 States by Sales
state_sales = df.groupby("State")["EV_Sales_Quantity"].sum().nlargest(10).reset_index()
plt.figure(figsize=(10,6))
sns.barplot(y="State", x="EV_Sales_Quantity", data=state_sales, palette=main_palette)
plt.title("Top 10 States by EV Sales", **title_style)
plt.xlabel("EV Sales")
plt.ylabel("State")
plt.show()

# Yearly Growth (Bar + Line)
yearly_sales = df.groupby("Year")["EV_Sales_Quantity"].sum().reset_index()
plt.figure(figsize=(8,5))
sns.barplot(x="Year", y="EV_Sales_Quantity", data=yearly_sales, palette=main_palette)
plt.plot(yearly_sales["Year"], yearly_sales["EV_Sales_Quantity"], marker="o", color="black")
plt.title("Yearly Growth in EV Sales", **title_style)
plt.show()

# Heatmap: State vs Year
pivot = df.pivot_table(values="EV_Sales_Quantity", index="State", columns="Year", aggfunc="sum")
plt.figure(figsize=(12,6))
sns.heatmap(pivot, cmap="YlGnBu", annot=False)
plt.title("EV Sales Distribution Across States & Years", **title_style)
plt.show()

# Donut Chart: Vehicle Type
vehicle_type_sales = df.groupby("Vehicle_Type")["EV_Sales_Quantity"].sum()
plt.figure(figsize=(8,8))
plt.pie(
    vehicle_type_sales, 
    labels=vehicle_type_sales.index, 
    autopct="%1.1f%%", 
    startangle=140, 
    colors=sns.color_palette(cat_palette),
    textprops={'fontsize': 7} 
)
centre_circle = plt.Circle((0,0),0.70,fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)
plt.title("EV Sales Distribution by Vehicle Type", **title_style)
plt.show()

# ========================
# Fixed Monthly Order
# ========================
month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]
df["Month_Name"] = pd.Categorical(df["Month_Name"], categories=month_order, ordered=True)
monthly_sales = df.groupby("Month_Name")["EV_Sales_Quantity"].sum().reset_index()

plt.figure(figsize=(10,5))
sns.lineplot(x="Month_Name", y="EV_Sales_Quantity", data=monthly_sales,
             marker="o", color="crimson")
plt.title("Monthly EV Sales Trend", **title_style)
plt.xlabel("Month")
plt.ylabel("EV Sales")
plt.grid(True, alpha=0.3)
plt.show()

# ========================
# Creative Visualizations
# ========================

# Treemap: Top 15 States
state_sales = df.groupby("State")["EV_Sales_Quantity"].sum().reset_index()
state_sales = state_sales[state_sales["EV_Sales_Quantity"] > 0]
state_sales = state_sales.sort_values("EV_Sales_Quantity", ascending=False).head(15)

sizes = state_sales["EV_Sales_Quantity"]
labels = state_sales["State"]

plt.figure(figsize=(12,6))
squarify.plot(
    sizes=sizes,
    label=labels,
    alpha=0.85,
    color=sns.color_palette(main_palette, len(sizes)),
    text_kwargs={'fontsize':12, 'weight':'bold'}
)
plt.title("Top 15 States by EV Sales", **title_style)
plt.axis("off")
plt.show()

# Stacked Area Chart: Vehicle Class Over Time
area_data = df.groupby(["Year", "Vehicle_Class"])["EV_Sales_Quantity"].sum().unstack().fillna(0)
area_data.plot(kind="area", stacked=True, cmap="Set2", alpha=0.9, figsize=(10,6))
plt.title("Yearly EV Sales Growth by Vehicle Class", **title_style)
plt.xlabel("Year")
plt.ylabel("EV Sales")
plt.legend(title="Vehicle Class")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="viridis", fmt=".2f")
plt.title("Correlation Heatmap of Numerical Features", **title_style)
plt.show()
