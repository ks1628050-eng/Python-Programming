"""n = int(input("enter a number: "))
i = 1
factorial = 1
while(i<n+1):
    factorial *=i
    i +=1

print(factorial)"""

n = int(input("enter a number: "))
factorial = 1

for i in range(1,n+1):
    factorial *=i

print(factorial)
