with open('notes.txt','w') as f:
    f.write("Learning python is fun!")

f=open("tasks.txt","r")
with open('notes.txt','r') as f:
    print(f.read())