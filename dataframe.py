import pandas as pd 

data ={
    "Name":["piyush","rahul","AMan","Rohit","Ram"],
    "Marks": [98,78,55,87,77],
    "Grades": ["A","B","C","A","B"],
    "Passed": [True,True,False,True,True]
}

df =pd.DataFrame(data)
print(df)
#      Name  Marks Grade  Passed
# 0  Piyush     78     B    True
# 1   Rahul     91     A    True
# 2   Priya     55     C   False
# 3    Amit     88     A    True
# 4   Sneha     67     B    True


print(df["Name"])
# 0    piyush
# 1     rahul
# 2      AMan
# 3     Rohit
# 4       Ram
# Name: Name, dtype: str

print(df["Marks"])
# 0    piyush
# 1     rahul
# 2      AMan
# 3     Rohit
# 4       Ram
# Name: Name, dtype: str

# access one row by index
print(df.iloc[0])
# Name      piyush
# Marks         98
# Grades         A
# Passed      True
# Name: 0, dtype: 



# for specific value
print(df["Marks"][0])   #98
