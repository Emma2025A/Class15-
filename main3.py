# nested while loop. If even then it will go into an infinte loop of bye
valid = False

while not valid: #using nested while loop

    try:

        n=int(input("Enter a number: "))

        #enter a even number

        while n%2==0:


            print("bye")

        valid = True

    except ValueError: 
        print("Invalid")