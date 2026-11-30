
# Practical 12: AI Learning Models
# Compare k-NN and Naive Bayes

import math

# Toy dataset: [Study Hours, Attendance]
X = [
    [1, 40],
    [2, 45],
    [3, 50],
    [5, 70],
    [6, 80],
    [7, 90]
]

# Labels: 0 = Fail, 1 = Pass
Y = [0, 0, 0, 1, 1, 1]

# Take input from user
hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))

test = [hours, attendance]

# -------------------------------
# Model 1: k-Nearest Neighbors
# -------------------------------

distances = []

for i in range(len(X)):
    d = math.sqrt(
        (X[i][0] - test[0]) ** 2 +
        (X[i][1] - test[1]) ** 2
    )
    distances.append((d, Y[i]))

distances.sort(key=lambda item: item[0])

k = 3
nearest = distances[:k]

pass_count = sum(label for distance, label in nearest)

knn_prediction = 1 if pass_count >= 2 else 0

# -------------------------------
# Model 2: Naive Bayes
# -------------------------------

# Calculate mean and variance
def calculate_stats(class_label):
    values = [X[i] for i in range(len(X))
              if Y[i] == class_label]

    means = []
    variances = []

    for j in range(2):
        mean = sum(row[j] for row in values) / len(values)
        variance = sum((row[j] - mean) ** 2
                       for row in values) / len(values)

        means.append(mean)
        variances.append(max(variance, 0.01))

    return means, variances


def gaussian_probability(value, mean, variance):
    exponent = math.exp(
        -((value - mean) ** 2) / (2 * variance)
    )

    return (1 / math.sqrt(2 * math.pi * variance)) * exponent


scores = {}

for label in [0, 1]:
    mean, variance = calculate_stats(label)

    # Equal class priors: 3 samples in each class
    probability = 0.5

    for j in range(2):
        probability *= gaussian_probability(
            test[j], mean[j], variance[j]
        )

    scores[label] = probability

nb_prediction = 1 if scores[1] > scores[0] else 0

# -------------------------------
# Compare Results
# -------------------------------

print("\n--- MODEL COMPARISON ---")

print("k-NN Prediction:",
      "PASS" if knn_prediction == 1 else "FAIL")

print("Naive Bayes Prediction:",
      "PASS" if nb_prediction == 1 else "FAIL")

if knn_prediction == nb_prediction:
    print("Both models give the same prediction.")
else:
    print("Both models give different predictions.")
