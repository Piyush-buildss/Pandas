import pandas as pd

data = {
    "Name":   ["Piyush","Rahul","Priya","Amit","Sneha"],
    "City":   ["Delhi","Mumbai","Delhi","Mumbai","Delhi"],
    "Salary": [25000, 45000, 35000, 65000, 30000]
}


df =pd.DataFrame(data)
print(df)


print(df.groupby("City")["Salary"].mean())

print(df.groupby("City")["Salary"].agg(["mean","max","min"]))