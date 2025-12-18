import pandas as pd
customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")
orders = pd.read_csv("data/orders.csv")
print("Loading data....")
print(f"Loaded customers: {len(customers)} - customers' row added. ")
print(f"Loaded orders: {len(orders)} - orders' row added. ")
print(f"Loaded products: {len(products)} - products' row added. ")
print("=" * 80)
miss_customer = customers.isna().sum()
miss_customer = miss_customer[miss_customer > 0]
for k , v in miss_customer.items():
    print(f"customers.csv::{v} missing values in {k}")
print("=" * 80)
miss_orders = orders.isna().sum()
miss_orders = miss_orders[miss_orders > 0]
for k , v in miss_orders.items():
    print(f"orders.csv: :{v} missing valuesin {k} ")
print("=" * 80)   
    
    
customers["city"] = customers['city'].fillna("Unknown")
customers['email'] = customers['email'].apply(lambda x : x.lower() if isinstance(x,str) else x)
customers["join_date"] = customers['join_date'].fillna("2023/01/01")
customers["join_date"]= pd.to_datetime(customers["join_date"])
customers = customers.drop_duplicates('customer_id')

orders['order_date'] = pd.to_datetime(orders['order_date'])
orders = orders[orders['customer_id'].isin(customers['customer_id'])]
orders = orders[orders['product_id'].isin(products['product_id'])]

#==================== Phase 2 =======================

master_data_frame = pd.merge(orders , customers , on= 'customer_id' )
master_data_frame = pd.merge(master_data_frame , products , on= 'product_id')
master_data_frame['total'] = master_data_frame['price'] * master_data_frame['quantity']
master_data_frame['order_date'] = pd.to_datetime(master_data_frame['order_date'])
master_data_frame['MonthYear'] = master_data_frame['order_date'].dt.to_period("M")

#==================== Phase 3 =======================
revenue_by_product = master_data_frame[master_data_frame['status']=='completed'].groupby('product_name', as_index=False)['total'].sum().sort_values('total',ascending=False)
print(revenue_by_product)
print("=" * 80)   
revenue_by_category = master_data_frame[master_data_frame['status']=='completed'].groupby('category', as_index=False)['total'].sum().sort_values('total',ascending=False)
print(revenue_by_category)
print("=" * 80)   
revenue_by_country = master_data_frame[master_data_frame['status']=='completed'].groupby('country', as_index=False)['total'].sum().sort_values('total',ascending=False)
print(revenue_by_country)
print("=" * 80)   

top_five_customers = master_data_frame.groupby('name', as_index =False )['total'].sum().sort_values('total' , ascending=False).head(5)
print(top_five_customers)
print("=" * 80)   

monthly_revenue = master_data_frame.groupby('MonthYear',as_index= False)['total'].sum().sort_values('total' , ascending=False)
print(monthly_revenue)
print("=" * 80)   

cancellation_rate = (master_data_frame.groupby('product_name').agg(cancellation_rate_column = ('status' , lambda x : (x == 'cancelled').mean()))*100).round(1)
print(cancellation_rate)
print("=" * 80)   

average_order_by_country = master_data_frame.groupby('country', as_index= False)['total'].mean()
print(average_order_by_country)
print("=" * 80)   

average_order_by_country.to_csv("data/analysis/average_order_by_country.csv")
cancellation_rate.to_csv("data/analysis/cancellation_rate.csv")
revenue_by_product.to_csv("data/analysis/revenue_by_product.csv")
revenue_by_category.to_csv("data/analysis/revenue_by_category.csv")
revenue_by_country.to_csv("data/analysis/revenue_by_country.csv")
top_five_customers.to_csv("data/analysis/top_five_customers.csv")
monthly_revenue.to_csv("data/analysis/monthly_revenue.csv")
print("All analysis saved!")


