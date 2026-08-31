f = open("file.i/o practice/file...2.txt", "r")


lines = f.readlines()
f.close()
a = open("file.i/o practice/file...2.txt", "w")
a.write(str(len(lines)))
a.close()