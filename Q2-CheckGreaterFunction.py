def Character(num1, num2):
    if num1 > num2:
        print(f"{num1} is greater")
    elif num2 > num1:
        print(f"{num2} is greater")
    else:
        print("Both numbers are equal")

a, b = map(int, input("Enter two numbers: ").split())

Character(a, b)

# Output:

# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 9>python Q2-CheckGreaterFunction.py
# Enter two numbers: 10 20
# 20 is greater
