def sum_digits(n):
    if n == 0:
        return 0
    else:
        return (n % 10) + sum_digits(n // 10)

number = int(input("Enter a number: "))
print(sum_digits(number))
