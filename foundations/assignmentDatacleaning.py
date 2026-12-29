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
# remove the rows with no payment method
print("Removing rows with no payment method.")
cleaned_data = cleaned_data.dropna(subset=['payment_method'])
print(cleaned_data.__len__())
print(cleaned_data.isna().sum())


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

#print(cleaned_data.groupby('payment_method').count())
#print(cleaned_data.groupby('payment_method').describe())

print(cleaned_data.to_string())
print(cleaned_data.__len__())

#write the cleaned data to a new CSV file
cleaned_data.to_csv('dataset/orders_cleaned.csv', index=True)