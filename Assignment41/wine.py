import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler 
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns


def border(X):
    print()
    print("="*40)
    print(X)
    print("="*40,"\n")

def Classifier():   
    ######################################
    # 1. Data loading
    ######################################

    border("# 1. Data loading")

    df = pd.read_csv("WinePredictor.csv")

    print("\n Some entries from dataset...\n")
    print(df.head())

    ######################################
    # 2. Data cleaning
    ######################################
    
    border("2. Data cleaning")

    initial_rows = df.shape[0]
    df.drop_duplicates(inplace=True)
    duplicate_count = initial_rows - df.shape[0]
    print(f"Removed {duplicate_count} duplicate rows.\n")

    # Ensure all features are strictly numeric
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    df.dropna(inplace=True)

    print("Droped Null values!!\n")


    print("Total records after cleaning : ", df.shape[0])
    print("Total columns after cleaning : ", df.shape[1])


    ######################################
    # 3. Independent and Dependent variable
    ######################################

    border("3. Independent and Dependent variable")

    X = df.drop(columns= "Class")
    Y = df["Class"]

    print("Input columns : ",X.columns.to_list())
    print("Output column : Class")

    ######################################
    # 4. Data splitting and scaling
    ######################################

    border("4. Data splitting and scaling")

    X_train, X_test, Y_train, Y_test = train_test_split(X,Y,random_state=42,test_size=0.2,stratify=Y)

    print("Shape of X_train : ", X_train.shape)
    print("Shape of X_test  : ", X_test.shape)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("\nFeature scaling completed successfully!")

    ###################################
    # 5. Hyperparameter tuning (SVM)
    ###################################

    border("5. Hyperparameter tuning.")  


    # Define a dictionary grid of all parameters you want to test
    param_grid = {
        'C': [0.1, 1, 10, 100],
        'kernel': ['linear', 'rbf', 'poly']
    }

    # GridSearchCV automatically runs every combination and finds the absolute best one
    grid = GridSearchCV(SVC(random_state=42), param_grid, refit=True, cv=5)
    grid.fit(X_train_scaled, Y_train)

    print(f"Best parameters found: {grid.best_params_}")
    print(f"Best cross-validation accuracy: {grid.best_score_ * 100:.2f}%")


    ###################################
    # 6. Final Model Testing
    ###################################
    border("6. Final Model Testing")

    # 1. Use the optimized 'grid' object to predict your scaled test data
    Y_pred = grid.predict(X_test_scaled)

    # 2. Print the overall classification accuracy score
    final_acc = accuracy_score(Y_test, Y_pred)
    print(f"Final Test Accuracy: {final_acc * 100:.2f}%\n")

    # 3. Print a detailed precision and recall report per wine class
    print("Final Classification Report:")
    print(classification_report(Y_test, Y_pred))

    # 4. Print the confusion matrix to see exact classification distributions
    print("Final Confusion Matrix:")
    print(confusion_matrix(Y_test, Y_pred))
    
    print("\nEnd of Classifier Pipeline")

    ###################################
    # 7. Data Visualization
    ###################################
    border("7. Data Visualization")

    #Confusion Matrix Heatmap ---
    plt.figure(figsize=(6, 5))
    cm = confusion_matrix(Y_test, Y_pred)
    
    # heatmap with annotations (numbers inside boxes)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Class 1', 'Class 2', 'Class 3'], 
                yticklabels=['Class 1', 'Class 2', 'Class 3'])
    
    plt.title('Final Model Confusion Matrix')
    plt.xlabel('Predicted Wine Class')
    plt.ylabel('Actual Wine Class')
    plt.tight_layout()
    plt.show()  # This pauses script execution until you close the window
    print("Displayed Confusion Matrix Heatmap successfully.")

     # --- PLOT 2: Scaled Feature Ranges Boxplot (The Fixed Version) ---
    plt.figure(figsize=(12, 6))
    
    # 1. Convert the scaled array back to a temporary DataFrame for plotting
    # We use X_train.columns to keep your original feature names
    df_scaled = pd.DataFrame(X_train_scaled, columns=X_train.columns)
    
    # 2. Pick the exact same sample features to compare
    sample_features = ['Alcohol', 'Malic acid', 'Alcalinity of ash', 'Magnesium', 'Proline']
    
    # 3. Create the box plot using the scaled data
    sns.boxplot(data=df_scaled[sample_features])
    
    plt.title('Comparison of Scaled Data Ranges (StandardScaler in Action)')
    plt.ylabel('Standardized Scale Value (Z-Score)')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.show()
    print("Displayed Scaled Feature Range Boxplot successfully.")

    border("----END----")

def main():
    Classifier()


if __name__ == "__main__":
    main()    