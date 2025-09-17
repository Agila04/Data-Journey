percent = int(input("Enter your percentage: "))
if(0 < percent<=100 ):
    if(100 <= percent <=90):
        print("Grade A")
    elif(75<=percent <=89 ):
        print("Grade B")
    elif(60<=percent<=74):
        print("Grade C")
    else:
        print("Fail")
else:
    print("Invalid Input!")