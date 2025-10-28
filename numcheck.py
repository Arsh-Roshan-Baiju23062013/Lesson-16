try:
    num1, num2=eval(input("Enter two numbers, separated by a comma: "))
    result=num1/num2
    print("Result is =", result)
except ZeroDivisionError:
    print("Division by 0 is an error!")
except SyntaxError:
    print("Comm is missing. Enter numbers separated by a comma like this-1,2")
except:
    print("Wrong Input")
else:
    print("No Exceptions")
finally:
    print("This will execute no matter what!")