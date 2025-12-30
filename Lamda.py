'''
def Square(x):
          return x*x

def Sum(x,y):
          return x+y
'''
#Same ways to write these functions in 1 line,
#Easier and convinent way:
Square=lambda x: x*x
Sum=lambda x,y:x+y
print(Square(9))
print(Sum(9,8))