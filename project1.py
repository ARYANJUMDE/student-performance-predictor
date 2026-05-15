import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,r2_score
import seaborn as sns


# Dataset Loading
df=pd.read_csv("student_data.csv")

# Information about dataset
print(df.info())

# Describing mathematical aspects of dataset
print(df.describe())

# Columns present in dataset
print(df.columns)

# Number of rows and number of columns
print(df.shape)

# Checking Null values is columns 
print(df.isnull().sum())

# Removing Null values if present
df=df.dropna()

# Printing top 5 rows of each column
print(df.head(5))

# One Hot Encoding
df_categorical=df.select_dtypes(include="object").columns
df = pd.get_dummies(df, columns=df_categorical, drop_first=True)
df = df.astype(int)

# Selecting features (Using 5 features for simplicity)
# X = df[["studytime", "absences", "failures", "G1", "G2"]]
# Y = df["G3"]

# Selecting All features
X=df.drop("G3",axis=1)
Y=df["G3"]

# Train Test Split Test
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)


# Model selection
model=LinearRegression()

# Training Model
model.fit(X_train,Y_train)

# Prediction 
Y_pred=model.predict(X_test)

# Scores/Evaluate
MAE_score=mean_absolute_error(Y_test,Y_pred)
print("MAE_SCORE:", MAE_score)

R2_score=r2_score(Y_test,Y_pred)
print("R2_SCORE:", R2_score)

# Plots
plt.scatter(df["studytime"],df["G3"])
plt.xlabel("Study Time")
plt.ylabel("Final Score")
plt.title("Study Time vs Final Grade")
plt.show()

plt.scatter(df["absences"],df["G3"])
plt.xlabel("Absences")
plt.ylabel("Final Score")
plt.title("Absence vs Final Grade")
plt.show()

plt.figure(figsize=(12,8))
sns.heatmap(df.corr(numeric_only=True),cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Prediction Example for 5 features
# prediction=model.predict([[3, 4, 0, 15, 16]])

# Prediction Example for all features
sample = X.iloc[[0]] # Takes 0th row as sample input for predictions
prediction = model.predict(sample)
print("Predicted Score:", prediction[[0]])
