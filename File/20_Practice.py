with open("tasks.txt","w") as f:
    f.write("Its tasks file")

p=open("tasks.txt","a")

string='''Task Completed!'''
p.write(string)

with open("tasks.txt","r") as p:
    print(p.read())

p=open("tasks.txt","r")
for line in p:
    print(line)