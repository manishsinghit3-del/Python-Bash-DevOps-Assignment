# 7. Initial Dictionary (Key: Student Name, Value: Grade)
students = {
    "Amit": "A",
    "Priya": "B",
    "Rohan": "C"
}
print("Initial Student Grades:", students)

# 8. Add a new student and grade
new_student = input("\nEnter new student name to add: ").strip().title()
if new_student in students:
    print(f"{new_student} Already exists!")
else:
    new_grade = input(f"Enter grade for {new_student}: ").strip().upper()
    students[new_student] = new_grade
    print(f"Success: {new_student} is added with grade '{new_grade}'.")

# 9. Update an existing student's grade
update_student = input("\nEnter student name to update grade: ").strip().title()
if update_student in students:
    updated_grade = input(f"Enter new grade for {update_student}: ").strip().upper()
    students[update_student] = updated_grade
    print(f"Success: {update_student} ka grade update hokar '{updated_grade}' ho gaya.")
else:
    print(f"Error: {update_student} list mein nahi mila, update nahi ho sakta.")
# 10. Print all student grades
print("\n--- All Student Grades ---")
for name, grade in students.items():
    print(f"Student: {name} | Grade: {grade}")