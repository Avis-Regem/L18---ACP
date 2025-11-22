age=int(input("Enter your age: "))
if age<0:
    print("Invalid age")
elif age>0:
    print("Valid Age!")
    if age%2==0:
        print("Your age is even")
    else:
        print("Your age is odd")
else:
    print("Wrong Input")


    
