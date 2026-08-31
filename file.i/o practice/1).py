f = open("file.i/o practice/poem.txt")
content = f.read()
if ("twinkle" in content ):
    print("twinkle is present")
else:
    print("not present")
f.close()