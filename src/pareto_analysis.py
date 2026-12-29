import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset

file_path = "data/Online Retail.xlsx"

df = pd.read_excel(file_path)

print("Data Loaded successfully")
print()
print("Shape")
print(df.shape)


print()
print("Columns")
print(df.columns.tolist())

print()
print("First 5 Rows:")
print(df.head())

print()
print("Data Types:")
print(df.dtypes)

print()
print("Missing Values:")
print(df.isnull().sum())

print()
print("Negative quantities:")
print((df["Quantity"]< 0).sum())

print()
print("Zero quentities:")
print((df["Quantity"] == 0).sum())

print()
print("Negative unit price:")
print((df["UnitPrice"]< 0).sum())

print()
print("Zero unit price:")
print((df["UnitPrice"] == 0).sum())

# Keep only normal sales transactions

sales_df = df[(df["Quantity"] > 0) &
(df["UnitPrice"] > 0)].copy()
print()
print("Original rows:",len(df))
print("Rows after filtering:", len(sales_df))
print("Rows removed:", len(df) - len(sales_df))

# Calculate revenue for each transaction

sales_df["Revenue"] = sales_df["Quantity"] * sales_df["UnitPrice"]

print()
print("Revenue calculated successfully!")

print()
print("Revenue Statistics:")
print(sales_df["Revenue"].describe())
 

#Aggregate revenue by product

product_sales = (sales_df.groupby("StockCode", as_index = False).agg(Revenue = ("Revenue","sum"), Description = ("Description", "first")))
print()
print("Number of products:", len(product_sales))

print()
print("Top 10 products by revenue:")
print(product_sales.sort_values("Revenue", ascending = False).head(10))

#Sort product by revenue from highest to lowest

product_sales = product_sales.sort_values("Revenue", ascending=False).reset_index(drop=True)

#Calculate total revenue

total_revenue = product_sales["Revenue"].sum()


#Calculate percentage of total revenue

product_sales["Revenue_Percentage"] = (product_sales["Revenue"]/total_revenue*100)

#Calculate cumulative percentage

product_sales["Cumulative_Percentage"] = (product_sales["Revenue_Percentage"].cumsum())

#Display Result

print()
print("Total revenue:",total_revenue)

print()
print("Top 10 products with cumulative percentage:")

print(product_sales[["StockCode", "Description", "Revenue", "Revenue_Percentage", "Cumulative_Percentage"]].head(10))



# 

#Pareto Chart

# 

import matplotlib.pyplot as plt

# Select products contributing up to approximately 80% of revenue

pareto_data = product_sales[product_sales["Cumulative_Percentage"] <= 80].copy()

# Include the first product that crosses the 80% threshold

if len(pareto_data) < len(product_sales):
   next_product = product_sales.iloc[[len(pareto_data)]]
pareto_data = pd.concat([pareto_data,next_product])

# Create Figure

fig,ax1 = plt.subplots(figsize=(14,7))

# Bar chart : Revenue

ax1.bar(range(len(pareto_data)),pareto_data["Revenue"],alpha=0.7)

ax1.set_xlabel("Products (ranked by revenue)")
ax1.set_ylabel("Revenue")
ax1.set_title("Pareto Analysis of Product Revenue")

# Line chart : Cumulative percentage

ax2 = ax1.twinx()

ax2.plot(range(len(pareto_data)), pareto_data["Cumulative_Percentage"],color="black",marker=".",linewidth=2)
ax2.set_ylabel("Cumulative Revenue Percentage")
ax2.set_ylim(0,100)

# 80% referance line 

ax2.axhline(y=80,color="red",linestyle="--",linewidth=1.5)

# Layout

plt.tight_layout()

# Save chart to output directory

plt.savefig("output/pareto_chart.png",dpi=300,bbox_inches="tight")
print("Pareto chart saved successfully!")
