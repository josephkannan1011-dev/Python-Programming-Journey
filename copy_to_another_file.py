def read(filename):
    try:
        with open(filename,"r") as file:
            file_read = file.readlines()
            return file_read
    except FileNotFoundError:
        print(f"{filename} File not found")
def write(filename,content):
    try:
        with open(filename,"w") as file:
            file_write = file.writelines(content)
    except FileNotFoundError:
        print(f"{filename} file not found") 


f=read("sample.txt")
print(f)
write("sample1.txt",f)