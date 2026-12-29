
print("===================================")
print("     STUDENT GRADE CALCULATOR")
print("===================================")

# Get student details
name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

subjects = []
total = 0

# Get marks for five subjects
print("\nEnter marks for five subjects:")

for i in range(1, 6):
    while True:
        try:
            marks = float(input(f"Enter marks for Subject {i}: "))
            if 0 <= marks <= 100:
                subjects.append(marks)
                total += marks
                break
            else:
                print("Enter marks between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

# Calculate results
average = total / 5
percentage = (total / 500) * 100

# Calculate grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Check pass or fail
if all(mark >= 35 for mark in subjects):
    result = "PASS"
else:
    result = "FAIL"

# Display result
print("\n===================================")
print("          STUDENT RESULT")
print("===================================")

print("Student Name:", name)
print("Roll Number:", roll_no)

print("\nSubject Marks:")
for i, marks in enumerate(subjects, start=1):
    print(f"Subject {i}: {marks}")

print("\nTotal Marks:", total, "/ 500")
print("Average:", average)
print("Percentage:", percentage, "%")
print("Grade:", grade)
print("Result:", result)

print("===================================")
