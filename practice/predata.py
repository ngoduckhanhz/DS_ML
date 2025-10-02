import numpy as np #Làm việc với các dữ liệu mảng nhiều chiều
import pandas as pd #Giúp làm việc với các dữ liệu dạng bảng
import matplotlib.pyplot as plt #Thư viện hỗ trợ trực quan hóa dữ liệu
# import seaborn as sns #Thư viện giúp trực quan hóa dữ liệu, được xây trên matplotlib
df=pd.read_csv("/Users/ngokhanh/Desktop/ML_DS_HUST/practice/Bangalore_House_Price_data/Bengaluru_House_Data.csv")
df.shape
print(df.head())
df_raw=df.copy()
# print(df_raw.info())
print(df_raw.describe())
def value_count(df):
  for var in df.columns:
    print(df[var].value_counts())
    print("--------------------------------")

value_count(df)
