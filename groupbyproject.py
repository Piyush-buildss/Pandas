import pandas as pd
data = {
    "Name":    ["Piyush","Rahul","Priya","Amit","Sneha","Raj"],
    "Section": ["A","B","A","B","A","B"],
    "Math":    [87, 67, 95, 45, 78, 60],
    "Science": [92, 78, 98, 52, 82, 55]
}

df =pd.DataFrame(data)


print(df.groupby("Section")["Math"].mean())


print(df.groupby("Section")["Science"].max())

print(df.groupby("Section")["Math"].agg(["mean","max"]))