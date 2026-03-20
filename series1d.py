# Topic -1 series and dataframes

# series = 1 columm - 1d
# dataframe= full table - 2d

import pandas as pd 


marks = pd.Series([78,66,87,66,77],
        index =["Pritam","rohit","Piyush","ram","hasnu"])

print(marks)
print(marks["Piyush"])
print(marks[marks>70])