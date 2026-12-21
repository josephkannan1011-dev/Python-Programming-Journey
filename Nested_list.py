python_students = [['Harry', 37.21], ['Berry', 37.21], ['Tina', 37.2], ['Akriti', 41], ['Harsh', 39]]
grades = []
for i in range(len(python_students)):
    grades.append(python_students[i][1])
unique_grades = set(grades)
sorted_grade = sorted(unique_grades)
sec_lowest = sorted_grade[1] 
for i in python_students:
    if i[1] == sec_lowest:
        print(i[0])