
# Student Marks and Grade Calculator

name = input("Enter student name: ")

# Get marks in 5 subjects
m1 = int(input("Enter marks in Subject 1: "))
m2 = int(input("Enter marks in Subject 2: "))
m3 = int(input("Enter marks in Subject 3: "))
m4 = int(input("Enter marks in Subject 4: "))
m5 = int(input("Enter marks in Subject 5: "))

# Calculate total, average and percentage
total = m1 + m2 + m3 + m4 + m5
average = total / 5
percentage = (total / 500) * 100

# Check grade
if m1 < 35 or m2 < 35 or m3 < 35 or m4 < 35 or m5 < 35:
    grade = "Fail"
elif percentage >= 90:
    grade = "A Grade"
elif percentage >= 75:
    grade = "B Grade"
elif percentage >= 60:
    grade = "C Grade"
else:
    grade = "Pass"

# Display result
print("\n--- Student Result ---")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Average:", average)
print("Percentage:", percentage, "%")
print("Grade:", grade)
