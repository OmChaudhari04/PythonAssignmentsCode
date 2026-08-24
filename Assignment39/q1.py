from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.metrics import accuracy_score,confusion_matrix,ConfusionMatrixDisplay
import matplotlib.pyplot as plt
df = pd.read_csv("student_performance_ml.csv")

feature_col = [
    "StudyHours",
    "Attendance",
    "PreviousScore",
    "AssignmentsCompleted",
    "SleepHours"
]
X = df[feature_col]
Y = df["FinalResult"]

X_train, X_test, Y_train, Y_test = train_test_split(X,Y,test_size=0.4,random_state=42)

model = DecisionTreeClassifier()

model = model.fit(X_train,Y_train)

Y_pred = model.predict(X_test)

print(f"{Y_pred} and {Y_test}")


print(accuracy_score(Y_pred,Y_test))

cm = confusion_matrix(Y_test,Y_pred)

disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['Class 0', 'Class 1'])
disp.plot(cmap=plt.cm.Blues)
#plt.show()

Y_test_pred = model.predict(X_test)
Y_train_pred = model.predict(X_train)

train_acc = accuracy_score(Y_train,Y_train_pred)
test_acc = accuracy_score(Y_test,Y_test_pred)

print(f"Training Accuracy: {train_acc * 100:.2f}%")
print(f"Testing Accuracy: {test_acc * 100:.2f}%")

print("="*50)

print("Training the Decision Tree in depth : 1\n")

model1 = DecisionTreeClassifier(max_depth=1)
model1 = model1.fit(X_train,Y_train)
Y_test_pred = model1.predict(X_test)
test_acc = accuracy_score(Y_test,Y_test_pred)
print(f"Testing Accuracy: {test_acc * 100:.2f}%\n")

print("="*50)

print("Training the Decision Tree in depth : 2\n")

model2 = DecisionTreeClassifier(max_depth=2)
model2 = model2.fit(X_train,Y_train)
Y_test_pred = model2.predict(X_test)
test_acc = accuracy_score(Y_test,Y_test_pred)
print(f"Testing Accuracy: {test_acc * 100:.2f}%\n")

print("="*50)

print("Training the Decision Tree in depth : None\n")

modelN = DecisionTreeClassifier(max_depth=None)
modelN = modelN.fit(X_train,Y_train)
Y_test_pred = modelN.predict(X_test)
test_acc = accuracy_score(Y_test,Y_test_pred)
print(f"Testing Accuracy: {test_acc * 100:.2f}%\n")

print("="*50)

new_sample = {
    "StudyHours" : [6],
    "Attendance": [85],
    "PreviousScore" : [66],
    "AssignmentsCompleted" : [7],
    "SleepHours": [7]

}

new = pd.DataFrame(new_sample)

new_pred = modelN.predict(new)

print(new_pred[0])