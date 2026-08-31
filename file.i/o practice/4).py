word ="donkey"
with open("project 1.py/snake,water,gun game.py/file.py/file.txt","r") as f:
    content = f.read()

contentnew = content.replace(word,"######")


with open("project 1.py/snake,water,gun game.py/file.py/file.txt", "w") as f:
    f.write(contentnew)