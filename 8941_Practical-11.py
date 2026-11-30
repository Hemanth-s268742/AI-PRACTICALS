
# Practical 11: Logical Inference Using Propositional Logic

print("STUDENT EXAM ELIGIBILITY SYSTEM")

# Taking input from the user
attendance = int(input("Enter attendance percentage: "))
fees_paid = input("Have you paid the fees? (yes/no): ").lower()
assignments = input("Have you completed all assignments? (yes/no): ").lower()

# Propositional logic
# A = Attendance is 75% or above
# F = Fees are paid
# S = Assignments are completed
# E = Student is eligible

A = attendance >= 75
F = fees_paid == "yes"
S = assignments == "yes"

# Logical inference: E = A AND F AND S
E = A and F and S

print("\n--- LOGICAL INFERENCE ---")
print("Attendance condition:", A)
print("Fees condition:", F)
print("Assignment condition:", S)

if E:
    print("\nConclusion: Student is ELIGIBLE for examination.")
else:
    print("\nConclusion: Student is NOT ELIGIBLE for examination.")

print("\nRule applied: A AND F AND S -> E")
