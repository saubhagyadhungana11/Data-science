import pandas as pd 

df = pd.read_csv("simple_students.csv",usecols=["Name","Score"])
# print(df.head(2))
# print(df.tail(2))
# print(df.info())
# print(df.describe())
print(df)




