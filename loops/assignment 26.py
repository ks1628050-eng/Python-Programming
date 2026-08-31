n = int(input("enter a number: "))


a,b = 0,1

for i in range(n):
    a,b = b,a+b
    print(a)

i = 1
while (i <= n):
    a,b = b,a+b
    print(a)
    i +=1
