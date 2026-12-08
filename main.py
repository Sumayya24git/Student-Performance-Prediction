print("My AI Journey Begins")
print("Project:Student Performance Prediction")
from dataset import X,y



print(X)
print(y)
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(X_train)
print(X_test)
from sklearn.linear_model import LinearRegression
import joblib

model = LinearRegression()

model.fit(X_train, y_train)
joblib.dump(model, "student_model.pkl")

print("Model Saved Successfully!")
loaded_model = joblib.load("student_model.pkl")
print("Model Loaded Successfully!")

print("Model Training Completed!")

from sklearn.metrics import mean_absolute_error, r2_score

y_pred = model.predict(X_test)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred)
plt.plot([0, 20], [0, 20], color="red")

plt.xlabel("Actual Grades")
plt.ylabel("Predicted Grades")
plt.title("Actual vs Predicted Grades")

plt.show()

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Actual Marks:", y_test.values)
print("Predicted Marks:", y_pred)
print("Mean Absolute Error:", mae)
print("R2 Score:", r2)
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

y_pred = loaded_model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Model Evaluation:")
print("MAE:", mae)
print("MSE:", mse)
print("R2 Score:", r2)

print("\nFeature Coefficients:")

for feature, coef in zip(X.columns, loaded_model.coef_):
    print(feature, ":", round(coef, 2))
    
import matplotlib.pyplot as plt
plt.scatter(y_test, y_pred)

plt.plot([0, 20], [0, 20], color="red")

plt.xlabel("Actual Grades")
plt.ylabel("Predicted Grades")
plt.title("Actual vs Predicted Grades")

plt.savefig("static/actual_vs_predicted.png")
plt.show()
import pandas as pd

studytime = int(input("Enter Study Time (1-4): "))
g1 = int(input("Enter First Period Grade (0-20): "))
g2 = int(input("Enter Second Period Grade (0-20): "))

new_student = pd.DataFrame({
    "studytime": [studytime],
    "G1": [g1],
    "G2": [g2]
})

prediction = loaded_model.predict(new_student)

print("Predicted Final Grade:", round(prediction[0], 2))