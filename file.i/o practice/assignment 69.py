a = input("Enter the text to append: ")


file = open("file.i/o practice/file.file.txt", "a")
file.write(a + "\n")
file.close()

print("Text appended successfully.")