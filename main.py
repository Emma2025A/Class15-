# Exception handling
try:
    number = int(input("Enter the number: "))
    print("The number entered was: ",number)
except ValueError as ex:
    print("The exceptional error is:", ex)