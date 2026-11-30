
# Practical 5: Rule-Based Expert System
# Student Advisory System

print("================================")
print("   STUDENT ADVISORY EXPERT SYSTEM")
print("================================")

# Get student details
name = input("Enter student name: ")

marks = int(input("Enter marks (0-100): "))
attendance = int(input("Enter attendance percentage: "))
study_hours = int(input("Enter daily study hours: "))

print("\nStudent Name:", name)
print("\nExpert System Analysis:")

# Rule-based decision making
if marks >= 75 and attendance >= 75:
    print("Result: Excellent Performance")
    print("Advice: Maintain your performance.")

elif marks >= 60 and attendance >= 75:
    print("Result: Good Performance")
    print("Advice: Practice more to improve your marks.")

elif marks >= 40 and attendance >= 75:
    print("Result: Average Performance")
    print("Advice: Focus more on difficult subjects.")

elif attendance < 75:
    print("Result: Low Attendance")
    print("Advice: Improve your attendance regularly.")

elif study_hours < 2:
    print("Result: Insufficient Study")
    print("Advice: Create a regular study timetable.")

else:
    print("Result: Needs Improvement")
    print("Advice: Study regularly and practice previous questions.")

# Additional study recommendation
if study_hours >= 5:
    print("Study Advice: Maintain a balanced study routine.")
else:
    print("Study Advice: Try to follow a consistent study schedule.")

print("\n================================")
print("       ANALYSIS COMPLETED")
print("================================")
