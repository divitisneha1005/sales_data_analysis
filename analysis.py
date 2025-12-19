import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
df=pd.read_csv("sales_data.csv")
print(df)
df["totalrevenue"]=df["Quantity"]*df["UnitPrice"]

df["OrderDate"]=pd.to_datetime(df["OrderDate"])

total_revenue=df["totalrevenue"].sum()
print("total revenue:",total_revenue)

df["Month"]=df["OrderDate"].dt.month
Monthly_sales = df.groupby("Month")["totalrevenue"].sum()
print(Monthly_sales)

Monthly_sales.plot(kind="line",marker="o")
plt.title=("monthly sales trends")
plt.xlabel("month")
plt.ylabel("revenue")
plt.show()

best_product=df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
print(best_product)

region_sales=df.groupby("Region")["totalrevenue"].sum()
print(region_sales)

salesperson_perf=df.groupby('SalesPerson')["totalrevenue"].sum().sort_values(ascending=False)
print(salesperson_perf)

payment_usage=df["PaymentMode"].value_counts()
print(payment_usage)

payment_usage.plot(kind="pie",autopct="%1.1f%%")
plt.title("Payment Mode Usage")
plt.ylabel("")
plt.show()