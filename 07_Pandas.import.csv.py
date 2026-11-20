import pandas as pd

df = pd.read_csv("03-ΘΕ-02-ΥΕ-03-dataset.csv",index_col=0)

print(df)

#Saves the data to a JSON file organized by columns. 
df.to_json("mydata.json",orient='columns')
#Saves the data to a JSON file organized by row index.
df.to_json("mydata2.json",orient='index')
