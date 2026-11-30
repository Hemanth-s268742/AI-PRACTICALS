
# Practical 7: Bayesian Network
# Student Performance Prediction

# Probability of Study Level
P_Study = {
    "Low": 0.4,
    "High": 0.6
}

# Probability of Attendance
P_Attendance = {
    "Low": 0.3,
    "High": 0.7
}

# Conditional Probability Table
# P(Performance | Study, Attendance)

CPT = {
    ("Low", "Low"):  (0.9, 0.1),
    ("Low", "High"): (0.6, 0.4),
    ("High", "Low"): (0.5, 0.5),
    ("High", "High"):(0.1, 0.9)
}

# Bayesian Inference Function
def predict_performance(study, attendance):

    # Get prior probabilities
    study_prob = P_Study[study]
    attendance_prob = P_Attendance[attendance]

    # Get conditional probabilities
    poor_prob, good_prob = CPT[(study, attendance)]

    # Calculate joint probabilities
    poor = study_prob * attendance_prob * poor_prob
    good = study_prob * attendance_prob * good_prob

    # Normalize probabilities
    total = poor + good

    poor = poor / total
    good = good / total

    return poor, good


# Main Program
print("====================================")
print(" STUDENT PERFORMANCE PREDICTION")
print("====================================")

# Get input from user
study = input("Enter Study Level (Low/High): ").strip().capitalize()

attendance = input(
    "Enter Attendance Level (Low/High): "
).strip().capitalize()

# Validate input
if study not in ["Low", "High"]:
    print("Invalid Study Level!")

elif attendance not in ["Low", "High"]:
    print("Invalid Attendance Level!")

else:

    # Perform Bayesian inference
    poor, good = predict_performance(study, attendance)

    # Display results
    print("\n-------- PREDICTION RESULT --------")

    print("Study Level:", study)
    print("Attendance:", attendance)

    print("Poor Performance Probability:",
          round(poor * 100, 2), "%")

    print("Good Performance Probability:",
          round(good * 100, 2), "%")

    if good > poor:
        print("\nFinal Prediction: GOOD PERFORMANCE")
    else:
        print("\nFinal Prediction: POOR PERFORMANCE")

    print("\nBayesian Inference Completed!")
