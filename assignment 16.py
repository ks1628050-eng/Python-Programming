string = input("Enter a string: ")
result = ""
for n in range(len(string)):
    if (n % 3) != 0:
        result += string[n]
print(result)




