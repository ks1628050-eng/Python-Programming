#programe to check if a date is valid or not
day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))
if month < 1 or month > 12:
    print("Invalid date")
elif day < 1:
    print("Invalid date")
else:
    if month in [1, 3, 5, 7, 8, 10, 12]:
        if day <= 31:
            print("Valid date")
        else:
            print("Invalid date")
    elif month in [4, 6, 9, 11]:
        if day <= 30:
            print("Valid date")
        else:
            print("Invalid date")
    elif month == 2:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            if day <= 29:
                print("Valid date")
            else:
                print("Invalid date")
        else:
            if day <= 28:
                print("Valid date")
            else:
                print("Invalid date")
                