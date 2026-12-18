<<<<<<< HEAD
=======

>>>>>>> 8772a92d54ab1bda28233ce2eaa6781c2666e5d4
from sklearn.tree import DecisionTreeClassifier

# 1. Training data
# Number of hours studied
X = [
    [1],
    [2],
    [3],
    [4],
    [5],
    [6],
    [7],
    [8]
]

# Exam results: 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 1, 1, 1, 1]

# 2. Create AI model
model = DecisionTreeClassifier()

# 3. Train the model
model.fit(X, y)

# 4. Give new input
study_hours = [[6]]

# 5. Predict the result
prediction = model.predict(study_hours)

# 6. Display output
if prediction[0] == 1:
    print("AI Prediction: Student will PASS")
else:
    print("AI Prediction: Student will FAIL")
