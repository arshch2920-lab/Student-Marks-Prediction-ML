import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# Load the sample dataset
data = pd.read_csv("student_data.csv")

print("\nSTUDENT MARKS PREDICTION USING LINEAR REGRESSION")
print("-" * 50)
print("Dataset preview:")
print(data.head())

# Input feature (study hours) and target (marks)
X = data[["study_hours"]]
y = data["marks"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate the model
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nMODEL EVALUATION")
print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"R2 Score: {r2:.3f}")

# Save the trained model
joblib.dump(model, "outputs/student_marks_model.pkl")

# Save an actual vs predicted graph
plt.figure(figsize=(8, 5))
plt.scatter(y_test, predictions)
plt.plot([0, 100], [0, 100], linestyle="--")
plt.xlabel("Actual Marks")
plt.ylabel("Predicted Marks")
plt.title("Actual vs Predicted Student Marks")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/actual_vs_predicted.png")
plt.close()

# Predict marks for a new student
print("\nTRY A NEW STUDENT")
try:
    hours = float(input("Enter study hours per day: "))
    if hours < 0 or hours > 24:
        print("Please enter study hours between 0 and 24.")
    else:
        new_data = pd.DataFrame({"study_hours": [hours]})
        predicted_marks = model.predict(new_data)[0]
        predicted_marks = max(0, min(100, predicted_marks))
        print(f"Estimated demonstration marks: {predicted_marks:.2f} / 100")
except ValueError:
    print("Please enter a valid number.")

print("\nGraph saved at: outputs/actual_vs_predicted.png")
print("Model saved at: outputs/student_marks_model.pkl")
