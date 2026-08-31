f = open("file.i/o practice/patients’ medical data.txt", "a")
name = input("enter patient name: ")
date = input("enter date of visit: ")
reason = input("enter reason for visit: ")
f.write(name + "," + date + "," + reason )
f.close()

f = open("file.i/o practice/patients’ medical data.txt", "r")
lines = f.readlines()
f.close()
update_name = input("enter name for update: ")
update_date = input("enter date for update: ")
update_reason = input("enter reason for update: ")
f = open("file.i/o practice/patients’ medical data.txt", "w")
for line in lines:
    if line.startswith(update_name + ","):
        f.write(update_name + "," + update_date + "," + update_reason)
    else:
        f.write(line)
f.close()

f = open("file.i/o practice/patients’ medical data.txt", "r")
lines = f.readlines()
f.close()
delete_name = input("enter name for deletion: ")
f = open("file.i/o practice/patients’ medical data.txt", "w")
for line in lines:
    if not line.startswith(delete_name + ","):
        f.write(line)
f.close()



