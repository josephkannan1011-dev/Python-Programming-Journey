def check_number(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")    
def display():
    num = int(input("Enter a number:"))
    check_number(num)        

display()