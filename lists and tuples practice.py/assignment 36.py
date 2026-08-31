lower = int(input("enter lower number"))
upper = int(input("enter upper number"))

for n in range(lower,upper + 1):
    if int(n**0.5)**2 == n:
        
         digit_sum = sum(int(d) for d in str(n))
        
         if digit_sum<10:
                print(n)
            