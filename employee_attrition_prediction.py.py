import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
#LOAD DATASET
df = pd.read_csv(r"C:\Users\tanup\Downloads\WA_Fn-UseC_-HR-Employee-Attrition.csv")
print("First 5 Rows:")
print(df.head())
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDataset Info:")
print(df.info())
#Target Column Check
print("\nAttrition Value Counts:")
print(df["Attrition"].value_counts())
#Drop Unnecessary Columns
drop_columns = [
    "EmployeeCount",
    "EmployeeNumber",
    "Over18",
    "StandardHours"
]
df.drop(columns=drop_columns, inplace=True)
print("\nColumns after dropping unnecessary columns:")
print(df.columns)
#Convert Target column to Numeric
df["Attrition"] = df["Attrition"].map({
    "Yes": 1,
    "No": 0
})
#Encode Categorical Columns
label_encoder = LabelEncoder()
for column in df.columns:
    if df[column].dtype == "object":
        df[column] = label_encoder.fit_transform(df[column])
print("\nData after Encoding:")
print(df.head())
#Feature Selection
x = df.drop("Attrition", axis=1)
y = df["Attrition"]
#Train-Test Split
x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.20,
    random_state=42
)
print("\nTraining Data Shape:", x_train.shape)
print("Testing Data Shape:", x_test.shape)
#Model Training
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)
model.fit(x_train, y_train)
#Prediction
y_pred = model.predict(x_test)
#Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("\nModel Accuracy:")
print(round(accuracy * 100, 2), "%")
#Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
#Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt="d")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()
#Feature Importance
importance = pd.DataFrame({
    "Feature": x.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop Important Features:")
print(importance.head(10))
plt.figure(figsize=(10, 6))
sns.barplot(
    x="Importance",
    y="Feature",
    data=importance.head(10)
)
plt.title("Top 10 Important Features")
plt.show()
print("\nProject Completed Successfully")
