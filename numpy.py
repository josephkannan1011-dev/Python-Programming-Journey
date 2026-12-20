def add(a,b):
    return a + b
def sub(a,b):
    return a - b
def mul(a,b):
    return a * b
def division(a,b):
    if b == 0:
        return "Cannot be divided by zero"
    else:
        return a / b

while True:
    print("Select any option:\n")
    print("1)Addition\n")
    print("2)Subtraction\n")
    print("3)Multiplication\n")
    print("4)Divison\n")
    print("5)Exit")
    choice = int(input("Enter a number:"))
    if choice == 5:
        print("Exiting the program")
        break
    a = int(input("Enter a:"))
    b = int(input("Enter b:"))
    if choice == 1:
        print("Add:",add(a,b))
    elif choice == 2:
        print("Sub:",sub(a,b))
    elif choice == 3:
        print("Mul:",mul(a,b))
    elif choice == 4:
        print("Div:",division(a,b))
    else:
        print("Invalid choice")