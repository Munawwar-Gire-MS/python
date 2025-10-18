string1 = input("Please enter the desired string\t: ")
s = string1.lower()  # makes it case-insensitive

total_vowels = (
    s.count('a') +
    s.count('e') +
    s.count('i') +
    s.count('o') +
    s.count('u')
)

print(f'{total_vowels} are total vowels and {s.count("a")} are total "a" in the string')