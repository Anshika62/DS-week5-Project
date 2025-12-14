import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import utils.transport
import utils.session
# Load datasets
sales = pd.read_csv("sales_data.csv")
churn = pd.read_csv("Week-5(pandas)\customer_churn.csv")
print("/n ---The DataSet is here ---")
print(sales.head())
print(churn.head())
print("/n --The structure of Dataset ---")
print(sales.info())
print(churn.info())
print(" ---Missing values are ---")
print(sales.isnull().sum())
print(churn.isnull().sum())

#-----Data Cleaning and Conversion-----
# Convert date column to datetime
sales['Date'] = pd.to_datetime(sales['Date'])

# Create total sales column
sales['Total_Sales'] = sales['Quantity'] * sales['Price']

# Extract month from date
sales['Month'] = sales['Date'].dt.month

#-----Customer Analysis-----
#Total Revenue by Customers
print("Here Top 5 Customers:")
Customer_sales = sales.groupby('Customer_ID')['Total_Sales'].sum()
Customer_sales = Customer_sales.sort_values(ascending=False)
print(Customer_sales.head())
top_customers = Customer_sales.head(5)

#-----Sales Pattern Analysis----
#Monthly Sales
Monthly_sales = sales.groupby('Month')['Total_Sales'].sum()
print(Monthly_sales)
#Product-wise Sales
Product_sales = sales.groupby('Product')['Quantity'].sum()
print(Product_sales)

#-----Pivot Table-----
pivot_table = pd.pivot_table(
    sales,
    values='Total_Sales',
    index='Month',
    columns='Product',
    aggfunc='sum',
    fill_value=0
)
print("PIVOT TABLE")
print(pivot_table)

#Customer Retention / Churn Analysis
Churn_rate = churn['Churn'].value_counts(normalize=True) * 100
print("Churn Percentage:")
print(Churn_rate)

#Bar Chart – Top Customers
plt.figure()
top_customers.plot(kind='bar')
plt.title("Top 5 Customers by Sales")
plt.xlabel("Customer ID")
plt.ylabel("Total Sales")
plt.show()

#Line Chart – Monthly Sales Trend
plt.figure()
Monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()

#Pie Chart – Customer Churn
plt.figure()
churn['Churn'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Customer Churn Distribution")
plt.ylabel("")
plt.show()

#----Final Summary Output----
print("--CUSTOMER SALES ANALYSIS REPORT--")
print("Total Revenue:", sales['Total_Sales'].sum())
print("Total Customers:", sales['Customer_ID'].nunique())
print("Average Order Value:", sales['Total_Sales'].mean())
print("Top Customer:", Customer_sales.idxmax())















