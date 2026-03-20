import pandas as pd 
import matplotlib.pyplot as plt
employee = {
    "Name": ["Rohit","Vansh","Cloude","Rohan","Aryan","Ned","Ayush","jon"],
    "Department":["cs","de","de","cs","it","de","cs","cs"],
    "Salary": [80000,60000,70000,65000,67000,50000,120000,45000],
    "Experince":[2,3,5,5,3,4,8,4],
    "City" : ["Lucknow","Delhi","Lucknow","Indore","Mumbai","Mumbai","Delhi","Indore"]

}

df =pd.DataFrame(employee)
avg_sal = df.groupby("Department")["Salary"].mean()
print(avg_sal)

df["Bonus"] =df["Salary"]/10
print(df["Bonus"])

df["Level"] = df["Salary"].apply(lambda x:
"Senior" if x >=80000 else
"Mid" if x >=60000 else
"Junior" if x >= 40000 else "Insternsip"
)
print(df["Level"])
print(df[df["Experince"]> 5])
print(df[df["Salary"] == df["Salary"].max()])
plt.bar(df["Department"], df["Salary"])
plt.title("Department Salary")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.show()
