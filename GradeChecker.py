
marks = int(input("Enter your marks: "))
# 1. 90+ : “A”
if marks>=90:
    print("Grade: A")
# 2. 80-89 : “B”
elif marks>=80:
    print("Grade: B")
# 3. 70-79 : “C”
elif marks>=70:
    print("Grade: C")
# 4. 60-69 : “D”
elif marks>=60:
    print("Grade: D")
# 5. 50-59 : “E”
else:
    print("Grade: F")