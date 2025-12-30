print("Enter the lements of list\n")
List=[]                        #Created empty list
for i in range (10):
   List.append(int(input()))   #Append is for list,Add is for set
                                                  
print (List)                                              
S=set(List)    #Converts list to set
List=list(S)   #Converts set to list
print(List)