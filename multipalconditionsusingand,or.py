english_marks = int(input("Enter English marks: "))
math_marks = int(input("Enter Math marks: "))

if english_marks > 80 and math_marks > 80:
    print("A grade")
elif english_marks > 80 or math_marks > 80:
    print("B grade")
else:
    print("C grade")