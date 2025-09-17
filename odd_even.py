a=float(input("ENTER THE NUMBER TO BE CHECKED: "))
if a.is_integer():
    if(int(a) %2 == 0):
        print(f"{int(a)} IS EVEN")
    else:
        print(f"THE NUMBER {int(a)} IS ODD")
else:
    print(f"{a} is not an integer therefore cannot be checked if odd or even.")

    #is_integer() is an inbuilt method for float datatype in python
#It ensures that the fractional part of the floating point number is zero
#It returns a boolean value as for if is true or false