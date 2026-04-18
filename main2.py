# Exception errors handling
try:
    num1 , num2 = eval(input("Enter two numbers seperated by a comma."))
    result = num1 / num2
    print("The result is: ",result)
except ZeroDivisionError: 
    print("Division by 0 is invalid")
except SyntaxError:
    print("Comma is missing.")
except:
    print("Incorrect input.")
else:
    print("No exceptions.")