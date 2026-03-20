import pandas as pd 

data ={
    "Name":["Piyush","Ram","Rohit","Walter","Jasse"],
    "Math":[90,78,67,88,72],
    "Science":[98,78,66,88,74],
    "English":[89,89,78,53,56]
}
df =pd.DataFrame(data)
print(df)

print(df["Name"])
print(df[0:3]) # for first 3 rows
print(df["Science"])
print(df[::-1]) # for reverse

