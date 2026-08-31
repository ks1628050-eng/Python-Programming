n = int(input("enter a number"))
if (n > 0):
    for i in range (2, n):
        if ((n % i) == 0):
            print(n , " is not a prime number")
            break
    else:
        print(n , "its a prime number ")

       
elif ( n == 0 or n == 1):
    print("enter a positive number")
else:
    print("enter a positive number")
