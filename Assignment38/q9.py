import pandas as pd
import  matplotlib.pyplot as plt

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


########   Q.3

print("Average study hours :",(df["StudyHours"].sum())/len(df)) # .mean() can be also used

print("Average attendance : ",(df["Attendance"].mean()))

print("Maximum previous score : ",(df["PreviousScore"].max()))

print("Minimum sleep hours : ",(df["SleepHours"].min()))


###### Q.4

print(df["FinalResult"].value_counts())

print("Percentage of passed students : ",((df["FinalResult"]==1).sum()/len(df))*100,"%")
print("Percentage of failed students : ",((df["FinalResult"]==0).sum()/len(df))*100,"%")

####### Q.5
analysis = df.groupby('FinalResult')[['StudyHours', 'Attendance']].mean()
print(analysis)

######## Q6

plt.hist(df["StudyHours"])
plt.show()

######## Q7
colors = ["green" if (score == 1) else "red" for score in df["FinalResult"] ]
plt.scatter(df["StudyHours"],df["PreviousScore"],c=colors)

plt.title("Study Hours vs Previous Score")  
plt.xlabel("Study Hours")               
plt.ylabel("Previous Score") 

plt.show()

######  Q8

plt.boxplot(df["Attendance"])

plt.title("Attendance")
plt.ylabel("Days")
plt.grid(axis='y', alpha=0.3)  

plt.show()

####### Q9 

student_numbers = range(1, len(df) + 1)

# Make the figure a little wider so all bars fit nicely
plt.figure(figsize=(10, 5))

# Plot Student Numbers on X-axis and Assignments Completed on Y-axis
plt.bar(student_numbers, df["AssignmentsCompleted"], color=colors)

plt.title("Assignments Completed by Each Student")
plt.xlabel("Student Number")
plt.ylabel("Assignments Completed")

# Add a custom legend so we know what the colors mean


plt.show()