import pandas as pd
#loading our e-commerce dataset
orders= pd.read_csv("olist_orders_dataset.csv")
print(orders.head())

#find the no.of rows and columns
print(orders.shape)

#display all columns names
print(orders.columns)

#get information about the dataset
print(orders.info())

#check missing values in each column
print(orders.isnull().sum())

#check duplicated records rows
print("Duplicated records:",orders.duplicated().sum())

#check data types of each column
print(orders.dtypes)


date_columns=[
"order_purchase_timestamp",
"order_approved_at",
"order_delivered_carrier_date",
"order_delivered_customer_date",
"order_estimated_delivery_date"
]

print("Available columns:", orders.columns.tolist())

for col in date_columns:
    orders[col]=pd.to_datetime(orders[col])
#print data_types after converting to datetime
print(orders.dtypes)

#calculate delivery time
orders["delivery_time"]=(orders["order_delivered_customer_date"]
                         - orders["order_purchase_timestamp"])
print(orders[["order_purchase_timestamp","order_delivered_customer_date","delivery_time"]].head())

#check different order status to find out where are the missing values gone
print(orders["order_status"].value_counts())

#finding missing delivery dates
missing_delivery=orders[orders["order_delivered_customer_date"].isnull()]
print(missing_delivery["order_status"].value_counts())

#reading customer dataset
customers=pd.read_csv("olist_customers_dataset.csv")
print(customers.head())

print(customers.shape)

print(customers.dtypes)

print(customers.isnull().sum())

print(customers.duplicated().sum())

print(customers["customer_id"].is_unique)

print(customers.columns)

print(customers["customer_zip_code_prefix"].is_unique)

print(customers["customer_unique_id"].duplicated().sum())

print(customers["customer_city"].value_counts().head(15))

print(customers["customer_state"].value_counts().head(15))


#MERGING OR JOING BOTH DATA FRAMERS ORDERS AND CUSTOMERS ON CUSTOMER_ID
merge_data=pd.merge(
    orders,
    customers,
      on="customer_id",
      how="inner"
      )
print(merge_data.head())
print(merge_data.columns)
print(merge_data.shape)
print(merge_data.isnull().sum())
print(merge_data["customer_city"].isnull().sum())
print(merge_data["customer_city"].value_counts().head(15))
print(merge_data.columns.tolist())
order_items = pd.read_csv("olist_order_items_dataset.csv")
merge_data = pd.merge(
    merge_data,
    order_items,
    on="order_id",
    how="inner"
)
print(merge_data["price"].sum())

print(merge_data.shape)
print(merge_data.isnull().sum())
print(merge_data.duplicated().sum())
print(merge_data.info())
print(merge_data.describe())

#to print total revenue 
merge_data["total_amount"]=(
    merge_data["price"]+merge_data["freight_value"]
)
print(merge_data[["price","freight_value","total_amount"]].head())

total_sales = merge_data["price"].sum()
print("Total Sales:", total_sales)

total_delivery=merge_data["freight_value"].sum()
print("Total Delivery Charges:", total_delivery)

order_revenue=merge_data.groupby("order_id")["total_amount"].sum()
print(order_revenue.head(10))
print(merge_data.columns.tolist())


city_revenue=merge_data.groupby("customer_city")["total_amount"].sum()
city_revenue=city_revenue.sort_values(ascending=False)
print(city_revenue.head(10))


print(list(orders.columns))
print(list(customers.columns))

customer_spending=merge_data.groupby("customer_id")["total_amount"].sum().sort_values(ascending=False)
print(customer_spending.head(10))

#we are taking out highest selled product from the dataset
product_sales=merge_data.groupby("product_id")["order_id"].count().sort_values(ascending=False)
print(product_sales.head(10))


#converting the order date to date_time format
merge_data["order_purchase_timestamp"]=pd.to_datetime(merge_data["order_purchase_timestamp"])
merge_data["month"]=merge_data["order_purchase_timestamp"].dt.month
merge_data["year"]=merge_data["order_purchase_timestamp"].dt.year
#calculating monthluy revenue now
monthly_revenue=merge_data.groupby(["year","month"])["total_amount"].sum().sort_values(ascending=False)
print(monthly_revenue.head())

status_percentage=merge_data["order_status"].value_counts(normalize=True)*100
print(status_percentage)


cancellation_percentage=merge_data["order_status"].value_counts(normalize=True)*100
print(cancellation_percentage)

merge_data["order_purchase_timestamp"] = pd.to_datetime(
    merge_data["order_purchase_timestamp"]
)

merge_data["order_delivered_customer_date"] = pd.to_datetime(
    merge_data["order_delivered_customer_date"]
)

#calculating delivery time 
delivered_orders=merge_data[merge_data["order_status"]=="delivered"].copy()
print(orders.columns.to_list())
delivered_orders["delivery_days"]=(delivered_orders["order_delivered_customer_date"]-delivered_orders["order_purchase_timestamp"]).dt.days

print(delivered_orders["delivery_days"])

average_delivery = delivered_orders["delivery_days"].mean()

print("Average Delivery Time:", average_delivery, "days")

median_delivery=delivered_orders["delivery_days"].median()
print("Median_delivery:", median_delivery, "days")


#Analyze late deliveries
merge_data["order_estimated_delivery_date"]= pd.to_datetime(merge_data["order_estimated_delivery_date"])

delivered_orders["delivery_days"]=(delivered_orders["order_delivered_customer_date"]-delivered_orders["order_estimated_delivery_date"]).dt.days

#calculate how many orders were late
late_orders=delivered_orders[delivered_orders["delivery_days"]>0]
print("late_orders:",len(late_orders))

late_percentage=(len(late_orders)/ len(delivered_orders))*100
print("late_percentage:",late_percentage,"%")                     

city_orders=merge_data["customer_city"].value_counts().head(10)
print("City Orders:", city_orders)

city_revenue=(merge_data.groupby("customer_city")["total_amount"].sum().sort_values(ascending=False))      
print("City Revenue:", city_revenue.head(10))


#check highest month revenue
merge_data["order_month"] = (
    merge_data["order_purchase_timestamp"].dt.month
)

monthly_orders = merge_data.groupby("order_month")["order_id"].nunique()

print(monthly_orders)

monthly_orders = monthly_orders.sort_values(ascending=False)

print(monthly_orders)


#monthly average order value
monthly_revenue=merge_data.groupby("order_month")["total_amount"].sum()
monthly_aov=monthly_revenue/monthly_orders
print(monthly_aov)


product_revenue=merge_data.groupby("product_id")["total_amount"].sum().sort_values(ascending=False)
print(product_revenue.head(10))
#product performance analysis
product_frequency=merge_data.groupby("product_id")["order_id"].count().sort_values(ascending=False)
print(product_frequency.head(10))


city_revenue=merge_data.groupby("customer_city")["total_amount"].sum().sort_values(ascending=False)
print(city_revenue.head(10))

city_customers=merge_data.groupby("customer_city")["customer_id"].nunique().sort_values(ascending=False)
print(city_customers.head(10))

monthly_revenue=merge_data.groupby("order_month")["total_amount"].sum().sort_index()
print(monthly_revenue.head(10))


#creating the monthly revenue graph of the olist e-commerce dataset
import matplotlib.pyplot as plt
monthly_revenue.sort_index().plot(kind="line",marker="o",figsize=(10,7),title=("Monthly Revenue Trend"))
plt.xlabel("month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


#find out how many monthly orders were placed each  month
monthly_orders = merge_data.groupby(
    merge_data["order_purchase_timestamp"].dt.month
)["order_id"].nunique()

print("Monthly Orders:")
print(monthly_orders)

monthly_aov = monthly_revenue / monthly_orders

print("Monthly Average Order Value:")
print(monthly_aov)
