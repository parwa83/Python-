# f=open("Text.txt","rt") 
# print(f.read()) 
# f.close()

#Same thing using with:

with open ("Text.txt","r") as f:
    print(f.read())

#With 'with' no need to close it