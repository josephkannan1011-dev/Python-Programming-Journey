person = {"name" : "Joseph" , "age": 21,"grade" : "A"}
print(person)
person["Dept"] = "Maths"

person["age"] = 19

if "grade" in person:
    del person["grade"]    

print(person)    