with open("file.i/o practice/this.txt") as f:
    content = f.read()

with open("file.i/o practice/this_copy.txt" , "w") as f:
    f.write(content)