import pandas as pd
data = {
    "Name":       ["Piyush","Rahul","Priya","Amit","Sneha"],
    "Math":       [87, None, 78, 67, 90],
    "Science":    [92, 78, None, 88, 82],
    "English":    [78, 88, 76, None, 85],
    "Attendance": [95, 82, None, 60, 88]
}

df =pd.DataFrame(data)


# for print missing values 
print(df.isnull().sum())

# fillna mean
df["Math"] =df["Math"].fillna(df["Math"].mean())
print(df["Math"])
df["English"]=df["English"].fillna(df["English"].mean())
# fill science with fillna(0)
df["Science"] =df["Science"].fillna(0)
print(df["Science"])


df =df.dropna(subset=["Attendance"])
print(df)

print(pd.DataFrame(df))