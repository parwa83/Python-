coordinates=(10,20)
print(coordinates[0])
print(coordinates[1])

#We're trying to modify tupple!
# coordinates[0]=50
#Throws errors as tupples are immutable.

#Then we converted it into list,Changed then 
# again converted back to tupple
cord=list(coordinates)
cord[0]=50
coordinates=tuple(cord)
print(coordinates)