def write_file(filename,user_input):
    try:
        updated_list = []
        with open(filename,"w") as file:
            for i in user_input:
                updated_list.append(i+"\n")
            file_write = file.writelines(updated_list)

            

    except FileNotFoundError:
        print("File not found!")
def read_file(filename):
    with open(filename,"r") as file:
        file_read = file.readlines()
        for i in file_read:
            print(i.strip())
user_input = ["Joe","Peter"]
write_file('sample.txt',user_input)
read_file('sample.txt')