import pandas as pd

data = {
    "Name":    ["Piyush","Rahul","Priya","Amit","Sneha"],
    "Math":    [87, 67, 95, 45, 78],
    "Science": [92, 78, 98, 52, 82],
    "English": [78, 88, 76, 40, 85]
}

df = pd.DataFrame(data)
print(df)

df["total"] = df["Math"] + df["Science"] + df["English"]
print(df["total"])

df["Average"] = df["total"] /3
print(df["Average"])

df["Grade"] =df["Average"].apply(lambda x :
  "A " if x >=80 else
  "B"  if x>=65 else
  "C" if x>=55  else
  "d" if x>40 else "f"

)
print(df["Grade"])

df["Status"] = df["Average"].apply(lambda x:"pass" if x >=40 else "fail")
print(df["Status"])