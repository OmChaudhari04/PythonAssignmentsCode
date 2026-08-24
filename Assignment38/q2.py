import pandas as pd

Path = "student_performance_ml.csv"

df = pd.read_csv(Path)

print("Dataset loaded succesfully!!")

print("First five entries : ")
print(df.head())

print("Last five entries : ")
print(df.tail())

print("Total number of rows : ",df.shape)

print("Column names : ",list(df.columns))

print("Data type of each column : \n",df.dtypes)

########  Q.2

print("Total number of students : ",len(df))

print("Count of passed students : ",(df["FinalResult"]==1).sum())

print("Count of failed students : ",(df["FinalResult"]==0).sum())
