with open("file.i/o practice/file...1.txt") as f:
    content1 = f.read()

with open("file.i/o practice/file...2.txt") as f:
    content2 = f.read()

if (content1 == content2):
    print("yes these are identical")
else:
    print("these are not identical")