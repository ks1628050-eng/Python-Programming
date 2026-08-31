a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

d = (b**2) - (4*a*c)
if d > 0:    
    root1 = -b + d**0.5 / (2*a)
    root2 = -b - d**0.5 / (2*a)
    print("Roots are real and different.")
    print("Root 1:", root1)
    print("Root 2:", root2)
elif d == 0:
    root = -b / (2*a)
    print("Roots are real and same.")
    print("Root:", root)
else:
    print("Roots are complex and different.")

