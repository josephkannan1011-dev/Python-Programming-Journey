students = {}
students["Joe"] = 80 
students["Kanna"] = 90 
avg = 0 
if len(students.values()) == 0:
    print("Cannot divided by zero")
else:
    for values in students.values():
        avg += values 
    tot = avg / len(students.values())
    print(tot)