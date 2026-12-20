def reverse(org_string):
    rev_string = ""
    for i in org_string:
        rev_string = i + rev_string 
    return rev_string   


def count_vowels(user_input):
    vowels = ['a','e','i','o','u']
    count = 0 
    for i in user_input:
        if i in vowels:
            count += 1 
    return count

def palindrome(org_string):
    reversed_string = reverse(org_string)
    if reversed_string.lower() == org_string.lower():
        print("palindrome")
    else:
        print("Not a palindrome")    
if __name__ == "__main__":
    org_string = input("Enter a string: ")
    print(reverse(org_string))

    user_input = input("Enter the value: ")
    print(count_vowels(user_input))

    palindrome(org_string)


    