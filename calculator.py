print("-"*50)
n1=int(input("enter the first number "))
n2=int(input("enter the second number "))
print("the opeartions can be done are")
print("1. addition\n2. subtraction\n3. multiplication\n4. division\n5. modulus\n6. percentge\n7. exit")
while(1):
    ch=int(input("enter your choice "))
    if(ch==1):
        print(n1,"+",n2,"=",n1+n2)
    elif(ch==2):
        print(n1,"-",n2,"=",n1-n2)
    elif(ch==3):
        print(n1,"x",n2,"=",n1*n2)
    elif(ch==4):
        print(n1,"/",n2,"=",n1/n2)
    elif(ch==5):
        print(n1,"mod",n2,"=",n1%n2)
    elif(ch==6):
        print(n1,"percent",n2,"=",(n1/n2)*100)
    elif(ch==7):
        print("exit")
    else:
        print("plese enter a valid choice")
    while(ch==7):
        exit()
print("-"*50)

