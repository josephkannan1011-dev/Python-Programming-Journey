name = input('Enter a name: ')
dict1 = {"alpha":[30,20,40],"Beta":[30,20,30]}
tot = 0 
if  name in dict1:
        for number in dict1[name]:
            tot +=  number
        avg = tot / len(dict1[name])
        print(f"{avg:.3f}")
else:
    print("There is no value as you entered Thank you ")