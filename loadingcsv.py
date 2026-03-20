import pandas as pd     
import matplotlib.pyplot as plt

df =pd.read_csv("student.csv")
print(df)


# for first 5 rows
print(df.head())

# for last 5 rows

print(df.tail())


# for row and column
print(df.shape)


# for column names
print(df.columns)


print(df.describe().round(2))
#        Math  Science  English  Attendance
# count  10.00    10.00    10.00       10.00
# mean   69.30    72.40    72.50       81.10
# std    20.78    19.36    20.63       15.57
# min    33.00    40.00    38.00       55.00
# 25%    56.25    56.25    54.50       71.25
# 50%    72.50    78.50    81.50       85.00
# 75%    85.75    86.50    88.00       93.75
# max    95.00    98.00    94.00       99.00

print(df[["Name","Attendance"]])
print(df[df["Attendance"]>80])
print(df[(df["Math"]>70) &(df["Science"]>75)])

topper =df[df["English"] == df["English"].max()]
print(topper)
print("hello WOrld")

