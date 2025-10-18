userip=input("Please enter the string to check if it is palindrome or not: \t")
value = userip.lower() == userip[::-1].lower()
print(value)