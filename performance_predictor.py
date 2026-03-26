import numpy as np
from sklearn.linear_model import LinearRegression


X = np.array([
    [2, 60, 5],
    [3, 65, 6],
    [4, 70, 6],
    [5, 75, 7],
    [6, 80, 7],
    [7, 85, 8],
    [8, 90, 8]
])


y = np.array([50, 55, 60, 70, 75, 85, 90])


model = LinearRegression()


model.fit(X, y)

print("===== Student Performance Predictor =====")


study_hours = float(input("Enter Study Hours: "))
attendance = float(input("Enter Attendance Percentage: "))
sleep_hours = float(input("Enter Sleep Hours: "))


prediction = model.predict([[study_hours, attendance, sleep_hours]])

score = prediction[0]


if score >= 80:
    result = "Excellent"
elif score >= 65:
    result = "Good"
elif score >= 50:
    result = "Average"
else:
    result = "Needs Improvement"

print("\nPredicted Score:", round(score, 2))
print("Performance Level:", result)