#Program to find the roots of a quadratic equation 

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

d = (b ** 2) - (4 * a * c)

if d > 0:
    root1 = (-b + d ** 0.5) / (2 * a)
    root2 = (-b - d ** 0.5) / (2 * a)
    print("Roots are real and different.")
    print("Root 1:", root1)
    print("Root 2:", root2)
elif d == 0:
    root = -b / (2 * a)
    print("Roots are real and the same.")
    print("Root:", root)
else:
    real_part = -b / (2 * a)
    imaginary_part = (-d ** 0.5) / (2 * a)
    print("Roots are imaginary.")
    print("Root 1: {} + {}i".format(real_part, imaginary_part))
    print("Root 2: {} - {}i".format(real_part, imaginary_part))


