import pandas as pd
import os

# Data cleaning assignment using pandas
# to clean the orders_messy.csv dataset

print("Current working directory: "+os.getcwd())
# Read the messy orders dataset 
data_set = pd.read_csv('dataset/orders_messy.csv', index_col='order_id')
print(data_set.head())
#print(data_set.info())
#print(data_set.describe())

#Check if there are any missing values in the dataset
print(data_set.isna().sum())
#discount_pct      10 missing values and payment_method    10 missing values
# As part of cleaning, handle missing items as
# Fill missing values for discount_pct as zero. 
print("Filling missing values for discount_pct with zero.")
cleaned_data = data_set.fillna({'discount_pct':0})
print(cleaned_data.__len__())

cleaned_data['payment_method'] = cleaned_data['payment_method'].fillna('None')
print("Filled missing values for payment_method with 'None'.")


cleaned_data = cleaned_data.drop_duplicates()
print("Removed duplicate rows.")
print(cleaned_data.__len__())
print(cleaned_data.isna().sum())

# I want to remove the outliers from the dataset
cleaned_data = cleaned_data[(cleaned_data['discount_pct'] >= 0) & (cleaned_data['discount_pct'] <= 100)]
print("Removed outliers from discount_pct column.")
print(cleaned_data.__len__())
print(cleaned_data.isna().sum())

# Want to remove the outliers in quantity column
cleaned_data.loc[cleaned_data['quantity'] < 1, 'quantity'] = 1
print("Updated outliers in quantity column with minimum value of 1.")
print(cleaned_data.__len__())
print(cleaned_data.isna().sum())

#some amount has $ sign, remove it ['total']
cleaned_data['total'] = cleaned_data['total'].str.replace('$', '', regex=False)
print("Removed $ sign from total column.")
cleaned_data['total'] = cleaned_data['total'].astype(float)
print("Converted total column to float.")
print(cleaned_data['total'].head())
print(cleaned_data['total'].dtype)



#update data in same format for columns holding category
cleaned_data['category'] = cleaned_data['category'].str.capitalize()
cleaned_data['category'] = cleaned_data['category'].str.strip()
print("Updated category column to uppercase and stripped leading/trailing spaces.")

print(cleaned_data.groupby('category').size())

cleaned_data.replace({'status':{'DELIVERED':'Delivered','delivered':'Delivered',"Delivered ":"Delivered"," Delivered":"Delivered"," Delivered ":"Delivered"}}, inplace=True)
cleaned_data.replace({'status':{'SHIPPED':'Shipped','shipped':'Shipped'," Shipped":"Shipped"," Shipped ":"Shipped"}}, inplace=True)
cleaned_data.replace({'status':{'cancelled':'Cancelled',' Cancelled':'Cancelled',' Cancelled ':'Cancelled'}}, inplace=True)
print(cleaned_data.groupby('status').size())

#update the date in same format for column order_date
#How to make the date is same format: its all in different formats
#date is in format 2025-09-29 for most entries
cleaned_data['order_date'] = pd.to_datetime(cleaned_data['order_date'],format='mixed')

print(cleaned_data.groupby('payment_method').count())
#print(cleaned_data.groupby('payment_method').describe())

print(cleaned_data.to_string())
print(cleaned_data.__len__())

#write the cleaned data to a new CSV file
cleaned_data.to_csv('dataset/orders_cleaned.csv', index=True)