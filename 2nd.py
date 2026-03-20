import pandas as pd
students = pd.DataFrame({
    "Name":   ["Piyush","Rahul","Priya","Amit","Sneha"],
    "Section":["A","B","A","B","A"]
})

marks = pd.DataFrame({
    "Name":    ["Piyush","Rahul","Priya","Amit","Sneha"],
    "Math":    [87, 67, 95, 45, 78],
    "Science": [92, 78, 98, 52, 82]
})

merged =pd.merge(students , marks, on="Name")
print(merged)

df =pd.DataFrame(merged)
print(df)

df["Average"] = (df["Math"] + df["Science"] )/2
print(df["Average"])

df["Grade"] =df["Average"].apply(lambda x:
"A" if x >=85 else
"b" if x>=70 else
"c" if x>=60 else
"d" if x>=40 else "fail"
)
print(df["Grade"])
print(df)