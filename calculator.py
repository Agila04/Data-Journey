while True:
    print("""Menu:\n(1)Add\n(2)Subtract\n(3)Multiply\n(4)Divide\n(5)Exit""")
    ch=int(input("Enter your choice"))
    if(ch==5):
        print("You have exited from the program!")
        break
    a=float(input("Enter the first number"))
    b=float(input("Enter the second number"))
    if(ch==1):
        print(f"Sum of {a} and {b} is: {a+b}")
    elif(ch==2):
        print(f"Difference of {a} and {b} is: {a-b}")
    elif(ch==3):
        print(f"Product of {a} and {b} is: {a*b}")
    elif(ch==4):
        if(b==0):
            print("ERROR! Division by zero not possible!")
        else:
            print(f"Division of {a} and {b} is: {a/b}")
    else:
        print("Invalid Input!")