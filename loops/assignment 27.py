# Program to find the sum of digits of a number 
n = int(input("enter a number a number: "))

n_abc = abs(n)
total = 0

while n_abc > 0:
  total += n_abc % 10
  n_abc //=10

print("sum of digits: ",total)




