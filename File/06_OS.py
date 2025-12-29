import os

a=os.listdir("dir")  #Lists all the directories inside dir
print(a)
print(os.getcwd())   #Prints current working directory 'cwd'
print(os.path.exists("dir"))  #Returns true as path to file exists
print(os.path.exists("cocomo")) #Returns false as path to file does't exists
#os.remove("file name")   #removes files
#os.rmdir("dir")    #removes empty directories