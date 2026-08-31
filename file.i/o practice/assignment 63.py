f = open("file.i/o practice/file...2.txt", "a")

roll_no = input("Enter your roll number: ")
name = input("Enter your name: ")
marks = input("Enter your marks: ")
f.write(roll_no + "," + name + "," + marks)
f.close