# Program to Put Even and Odd elements in a List into Two Different Lists 

a = [1,67,90,45,34,65,4]

odd = []
even = []

for num in a:
    if num%2==0:
        even.append(num)

    else:
        odd.append(num)

print(odd)
print(even)