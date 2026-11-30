import pandas as pd

df_clean = pd.read_csv("messy_students.csv",na_values=["N/A"],skipfooter=1,engine="python")
print(df_clean)
df_clean.info()
df_clean.describe()


