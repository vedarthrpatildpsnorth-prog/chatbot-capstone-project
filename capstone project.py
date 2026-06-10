from turtle import *

def aboutyou():
    age = int(input("How old are you? "))
    print(f"Wow cool your {age} years old!")
    hight = input("how many feet tall are you? ")
    print(f"Awsome I'm also {hight} feet tall!")
    color = input("What is your favorite color? ")
    print(f"I also like {color}")
    zoo = input("What is your favorite zoo? ")
    answer = input(f"are there lions in {zoo} ")
    if answer == "yes":
        print("cool")
    else:
        print("Aww...")
def longestword():
    print("the longest word is pneumonoultramicroscopicsilicovolcanokoniyosis")
def calculator():
    
    operator = input("What opeartion you want to perform [addition, subtraction, multiplication and division]: ").lower()
    if operator == "addition":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter a second number: "))
        print(f"The addition of {num1} and {num2} is {num1+num2}")
    elif operator == "subtraction":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter a second number: "))
        print(f"The subtraction of {num1} and {num2} is {num1-num2}")
    elif operator == "multiplication":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter a second number: "))
        print(f"The multiplication of {num1} and {num2} is {num1*num2}")
    elif operator == "division":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter a second number: "))
        if num2!= 0:
            print(f"The division of {num1} and {num2} is {num1/num2}")
        else:
            print("Cannot divide by zero")
    else:
        print("Invalid input")

def flag():
    penup()
    goto(-300,300)
    pendown()
    fillcolor("red")
    begin_fill()
    for i in range(2):
        forward(600)
        right(90)
        forward(400)
        right(90)
    end_fill()
    forward(250)
    right(90)
    penup()
    forward(50)
    left(90)
    pendown()
    pencolor("white")
    fillcolor("white")
    begin_fill()
    forward(80)
    right(90)
    forward(80)
    left(90)
    forward(80)
    right(90)
    forward(80)
    right(90)
    forward(80)
    left(90)
    forward(80)
    right(90)
    forward(80)
    right(90)
    forward(80)
    left(90)
    forward(80)
    right(90)
    forward(80)
    right(90)
    forward(80)
    left(90)
    forward(80)

    end_fill()

    hideturtle()
    mainloop()
def mathquiz():
    score = 0
    num1 = int(input("19 + 48 = "))
    if num1 == 67:
        score = score + 1
        print("Correct")
    else:
        print("incorrect")
    num1 = int(input("31 - 10 = "))
    if num1 == 21:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("2 * 8 = "))
    if num1 == 16:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("20 // 5 = "))
    if num1 == 4:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("41 + 12 = "))
    if num1 == 53:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("54 - 21 = "))
    if num1 == 33:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("6 * 8 ="))
    if num1 == 48:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("10 // 5 = "))
    if num1 == 2:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("34 + 21 = "))
    if num1 == 55:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    num1 = int(input("5 * 10 = "))
    if num1 == 50:
        score = score + 1
        print("correct")
    else:
        print("incorrect")
    print(f"your total score is {score}")
       

name = input('My name is alexa what do you want me to call you? ')
print(f"hello {name} ")
print()
print("What would you like to do today?")
print("1.About you")
print("2.Longest word(real)")
print("3.Calculator")
print("4.Flag")
print("5.Math quiz")
print()
choice = input("Please enter a number [1-5]: ")
if choice == "1":
    aboutyou()
elif choice == "2":
    longestword()
elif choice == "3":
    calculator()
elif choice == "4":
    flag()
elif choice == "5":
    mathquiz()
else:
    print("invalid choice")