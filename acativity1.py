try :
    num=int(input("Enter a number:"))
    print(num)
except ValueError as x:
    print("The exception is",x)

print("Outside the try block")