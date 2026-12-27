import datetime
def log(file_name,log_message):
    try:
        with open(file_name,"a")as file: 
            timestamp = datetime.datetime.now()
            time = timestamp.strftime("%Y-%m-%d %H:%M:%S")
            file_write = file.write(f"{time} - {log_message}\n")
            print(f"{time} - {log_message}\n")


    except FileNotFoundError:
        print(f"{file_name} file is not found")

log_message = input("Enter a text:")

log("sample.txt",log_message)