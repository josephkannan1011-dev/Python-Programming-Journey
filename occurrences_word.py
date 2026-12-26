def count_occurrences_word(filename,specific_word):
    try:
        with open(filename,"r") as file:
            file_read = file.readlines()
            count = 0 
            for i in file_read:
                lower_case = i.lower()
                content = lower_case.split()
                count += content.count(specific_word)
            return count
    except FileNotFoundError:
        print(f"{filename} file does not exists")

specific_word = input("Enter a word:")
word = specific_word.lower()
print(count_occurrences_word("sample.txt",word))

