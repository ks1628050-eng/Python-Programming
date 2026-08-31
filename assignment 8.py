a = int(input("Enter number of students in class A: "))
b = int(input("Enter number of students in class B: "))
c = int(input("Enter number of students in class C: "))

if (a % 2) == 0:
    a_desks = a // 2
else:
    a_desks = (a + 1) // 2

if (b % 2) == 0:
    b_desks = b // 2
else:
    b_desks = (b + 1) // 2

if (c % 2) == 0:
    c_desks = c // 2
else:
    c_desks = (c + 1) // 2

total_desks = a_desks + b_desks + c_desks
print("Total number of desks required:", total_desks)