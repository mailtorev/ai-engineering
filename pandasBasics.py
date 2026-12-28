import pandas as pd
import os
'''Pandas Basics Example'''
'''This script demonstrates basic operations with pandas Series and DataFrames. '''
'''

series = pd.Series([2,'452',234,676,890,123,87,90,34,56], index=['a','b','c','d','e','f','g','h','i','j'])
print(series.iloc[3])

myDict = { "Name":["Alice", "Bob", "Charlie"],"Age":[25, 30, 35]}
df = pd.DataFrame(myDict,index=['student1', 'student2', 'student3'])
print(df)

print(df.loc['student2'])

print(df.iloc[0])

print(df["Name"])

print(df.loc['student1']["Name"])
print(df.loc[['student1'], ['Name','Age']])

new_df = pd.DataFrame({ "Name":["Ram"],"Age":[28]}, index=['student4'])
print(new_df)

df = pd.concat([df,new_df])
print(df)

'''

print(os.getcwd())
data_set = pd.read_csv('employees_messy.csv', index_col='employee_id')
#print(data_set)

#print(data_set.to_string())
#print(data_set.loc[178:200:2])

#filtered_data = data_set[(data_set['age']>30 )& (data_set['department']=='HR')]
#print(filtered_data.__len__())
#print(filtered_data.to_string())

#aggregate functions

print(data_set.sum(numeric_only=True))

#print(data_set['salary_usd'].dtype)
#print(data_set.mean(numeric_only=True))
#print(data_set.median(numeric_only=True))
#print(data_set.max(numeric_only=True))
#print(data_set.min(numeric_only=True))
#print(data_set.count(numeric_only=True))

#print(data_set['age'].min())
#print(data_set['age'].max())
#print(data_set['age'].median())

#print(data_set.groupby('department')["experience_years"].mean())

clean_data  = data_set.drop(columns=['remote','join_date'])
print(clean_data.__len__())
#clean_data = clean_data.dropna(subset=['age','salary_usd','department'])
clean_data = clean_data.drop_duplicates(subset=['name'])
#print(clean_data.to_string())
print(clean_data.__len__())

#print(clean_data["age"].isna())
#print(clean_data["age"].dtype)

clean_data = clean_data.fillna({'age': '55'})

print(clean_data.__len__())


clean_data = clean_data.replace({'department':{"Engineering": "ENGINEERING","engineering": "ENGINEERING","Engineering ":"ENGINEERING"}})
print(clean_data.to_string())