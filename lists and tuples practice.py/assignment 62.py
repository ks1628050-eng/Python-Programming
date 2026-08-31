def reverse_sequence():
    num = int(input("Enter a number: "))
    if num == 0:
        return
    reverse_sequence()
    print(num)

reverse_sequence()
