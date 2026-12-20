import re 

def clean_text(text):
    text = re.sub(r"[^\w\s]","",text)
    print(text)
    text = " ".join(text.split())
    print(text)
    return text.lower()
input_text = "    Hello, World.!!! Welcome to python , Programming........ "
cleaned_text = clean_text(input_text)
print("Cleaned Text:",cleaned_text)