sentence = input("Enter the input:")
dictionary = {}
for i in sentence:
    if i in dictionary:
        dictionary[i] += 1
    else:
        dictionary[i] = 1 

print(dictionary)        
