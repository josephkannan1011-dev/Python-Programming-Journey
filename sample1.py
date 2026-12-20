num = int(input("Enter a number:"))
temp = 1
if num == 0:
    temp = 1
    print(f"The factorial of {num} is:{temp}")  
elif num < 0 :
    print("Factorial is not defined for negative numbers")
else:
    while num > 0: 
        temp *= num
        num -=1
    print(f"The Factorial is :{temp}")
