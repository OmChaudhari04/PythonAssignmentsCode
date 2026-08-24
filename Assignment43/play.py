import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score




def border(X):
    print()
    print("="*40)
    print(X)
    print("="*40,"\n")

def CheckAccuracy(df):
    """
    Step 5: Calculates accuracy by splitting the dataset into two equal parts 
    (50% training, 50% testing) and evaluates varying values of K.
    """
    border("Step 5: Calculating Accuracy via CheckAccuracy()")
    
    # 1. Feature extraction
    X = df[['Wether', 'Temperature']].values
    Y = df['Play'].values
    
    # 2. Divide the dataset into two EQUAL parts (test_size = 0.5)
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.5, random_state=42)
    
    print(f"Dataset splits: Training samples = {len(X_train)} | Testing samples = {len(X_test)}\n")
    
    # 3. Calculate Accuracy by dynamically changing value of K
    for k in range(2,20):
        knn_model = KNeighborsClassifier(n_neighbors=k)
        knn_model.fit(X_train, Y_train)
        Y_pred = knn_model.predict(X_test)
        
        acc = accuracy_score(Y_test, Y_pred)
        print(f"Accuracy with K = {k}: {acc * 100:.2f}%")    

def main():
    border("Data Loading!!!")
    df = pd.read_csv("MarvellousInfosystems_PlayPredictor.csv")
    print(df.head())

    border("Data cleaning and manipulating!!!")

    print("Null values per column:")
    print(df.isnull().sum())
    df = df.dropna(subset=['Wether', 'Temperature'])

    le_wether = LabelEncoder()
    le_temp = LabelEncoder()
    le_play = LabelEncoder()

    df['Wether'] = le_wether.fit_transform(df['Wether'])
    df['Temperature'] = le_temp.fit_transform(df['Temperature'])
    df['Play'] = le_play.fit_transform(df['Play'])

    print("\nData Clening and Manipulating is done!!!")


    
    border("Model Training!!!")
    model = KNeighborsClassifier(n_neighbors=3)
    X = df[['Temperature','Wether']].values
    Y = df['Play'].values

    X_train, X_test, Y_train, Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)

    model = model.fit(X_train,Y_train)

    print("Model Trained Successfully!!!")


    border("Model Testing!!!!")
    Y_pred = model.predict(X_test)

    print(Y_pred,Y_test)

    border("Accuracy!!!")
    Acc = accuracy_score(Y_test,Y_pred)

    print(f"Accuracy: {Acc * 100:.2f}%\n")
    

    CheckAccuracy(df)



if __name__ == "__main__":
    main()        