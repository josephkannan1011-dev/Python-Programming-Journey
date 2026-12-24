def count_words(filename):
    try:
        with open(filename,'r') as file:
            file = file.readlines()
        lines = len(file)
        count = 0     
        for i in file:
            word = i.split()
            character = i.split(',')
            for j in word:
                count_word += 1
            for k in character:
                count_character += 1    
        print(count_character)
        print(lines)
    except:
        print("File not found error")

count_words('sample.txt')
