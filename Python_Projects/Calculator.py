def main():
    a=input("Enter first number: ")
    b=input("Enter second number: ")
    print("What operation would you like to perform?")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    choice=input("Enter choice(1/2/3/4): ")

    match choice:
       case '1':
        print(a,"+",b,"=",float(a)+float(b))
       case '2':
        print(a,"-",b,"=",float(a)-float(b))
       case '3':
        print(a,"*",b,"=",float(a)*float(b))
       case '4':
         if float(b)!=0:
             print(a,"/",b,"=",float(a)/float(b))
         else:
            print("Error! Division by zero.")   
       case _:
        print("Invalid input")     

if __name__=="__main__":
    main() 

