def factorial(num):
    if num > 0:
        temp = 1
        for i in range(1,num+1):
            temp *= i 
        print(temp)
    elif num == 0:
        temp = 1 
        print(temp)
    else:
        print("Negtive numbers are not allowed")
               

num = int(input("Enter a number:"))         
factorial(num)    