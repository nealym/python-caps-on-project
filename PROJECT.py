from turtle import*
def flag():
    fillcolor('red')
    penup()
    goto(-300, 300)
    pendown()
    begin_fill()
    for i in range(4):
        forward(600)
        right(90)
    end_fill()

    fillcolor('white')
    color('white')

    penup()
    goto(-60, 150)
    pendown()
    begin_fill()
    for i in range(2):
        forward(120)
        right(90)
        forward(300)
        right(90)
    end_fill()

    penup()
    goto(-150, 60)
    pendown()
    begin_fill()
    for i in range(2):
        forward(300)
        right(90)
        forward(120)
        right(90)
    end_fill()


    mainloop()
def jokes():
    joke=input("Do you want to hear a joke (Yes/No) : ")
    if joke.lower() == 'yes':
        print("Why did the chicken cross the road.... to get to the other side")
        print("Funny right..?")

def addition(x,y):
    return x+y
def subtraction(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):
    return x/y
    

    
print("Hi my name is ALEXA ")
name=input("What would you like me to call you : ")
while True:
    print(f"Hi! {name} what would you like today option 1, 2, 3 or 4")
    print("1: Switzerland Flag \n2: Joke\n3: Calculator \n4: Exit")
    user_input =int(input("Put the number of your choice : "))
    if user_input == 1:
        flag()
    elif user_input == 2:
        jokes()
    elif user_input == 3:
        print("1.Addition\n2.Subtraction \n3.Multipilciation \n4.Division")
        user_choice = int(input("Enter any number of your choice: {1-4}: "))
        if user_choice == 1:
            num_1 = float(input("Enter first number: "))
            num_2 = float(input("Enter second number: "))
            result = addition(num_1, num_2)
            print(f"The addidtion of {num_1} and {num_2} is {result}")
        elif user_choice == 2:
            num_1 = float(input("Enter first number: "))
            num_2 = float(input("Enter first number: "))
            result = subtraction(num_1, num_2)
            print(f"The Subtraction of {num_1} and {num_2} is {result}")
        elif user_choice == 3:
            num_1 = float(input("Enter first number: "))
            num_2 = float(input("Enter first number: "))
            result = multiplication(num_1, num_2)
            print(f"The Multipilciation of {num_1} and {num_2} is {result}")
        elif user_choice == 4 :
            num_1 = float(input("Enter first number: "))
            num_2 = float(input("Enter first number: "))
            if num_2!=0:
                result =  division(num_1, num_2)
                print(f"The Division of {num_1} and {num_2} is {result}")
            else:
                print("You cannot divide a number by zero")
            

        else:
            print("invialid choice")

    elif user_input==4:
        print("Good Bye")
        break        

        
    else:
        print("invalid choice")