def count_vowels(s):
    count = 0
    for ch in s:
        if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' \
           or ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U':
            count = count + 1
    return count

string = input("Enter a string: ")
print("Number of vowels:", count_vowels(string))
