words =  ["donkey","lion","tiger"]
with open("project 1.py/snake,water,gun game.py/file.py/file.txt","r") as f:
    content = f.read()

for word in words:

 content = content.replace(word,"#"*len(word))


with open("project 1.py/snake,water,gun game.py/file.py/file.txt", "w") as f:
    f.write(content)