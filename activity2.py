try:
    num1=int(input("Enter your first number:"))
    num2=int(input("Enter your second number:"))
    r=num2/num1
    print("Result of",num2,"divided by",num1,"is",r)

except ZeroDivisionError:
    print("Division is not applicable by Zero")
except ValueError:
    print("Needs to be a numerical value")
except NameError as x:
    print('The exception is',x)
except:
    print("some error has occured")
finally:
    print("This will execute nomatter what...")