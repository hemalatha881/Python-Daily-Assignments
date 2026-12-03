
# Python String Operations and Transformations

# 1. Type Conversion: Convert an integer into a string
num = 9
n = str(num)
print(type(n))


# 2. Length: Find the number of characters in a password
password = "123d"
print(len(password))


# 3. Count: Count the occurrences of a word in a string (case-insensitive)
text = """
python is an easy language
python is powerful
Python is loved by all
"""
print(text.lower().count("python"))


# 4. Replace: Replace commas with dots in a string
p = "123,45"
print(p.replace(",", "."))


# 5. String Cleaning: Remove currency symbols and format the price
d = "$1,299.99"
print(d.replace("$", "").replace(",", ""))


# 6. String Concatenation: Combine two strings using the + operator
first_name = "Jeon"
last_name = "Jungkook"
print(first_name + " " + last_name)


# 7. F-Strings: Insert variables directly into a string
name = "Jeonghan"
age = 30
print(f"My name is {name} and my age is {age}")


# 8. Split: Divide a string into a list using a hyphen as a separator
name = "jeon-junk-kook"
n = name.split("-")
print(n)


# 9. String Repetition: Repeat a string three times using *
print("ha" * 3)


# 10. Indexing: Access a character using its negative index
text = "python"
print(text[-6])


# 11. Slicing: Extract characters from index 2 to 3
text = "python"
print(text[2:4])


# 12. Slicing: Extract all characters from the starting index
print(text[0:])


# 13. Slicing: Extract all characters except the last two
print(text[:-2])


# 14. Slicing: Extract the complete string
print(text[:])


# 15. RStrip: Remove whitespace from the right side of a string
text = " engineering  btech  "
print(text.rstrip())


# 16. LStrip: Remove whitespace from the left side of a string
print(text.lstrip())


# 17. Strip: Remove specified characters from both ends of a string
text = "###jk##"
print(text.strip("#"))


# 18. Strip: Check whether a string contains leading or trailing whitespace
t = "   jeonghan "
print(len(t) == len(t.strip()))


# 19. Upper: Convert all characters into uppercase
print("taehyung".upper())


# 20. Lower: Convert all characters into lowercase
print("SeokJin".lower())


# 21. Startswith: Check whether a phone number starts with the country code +91
print("+91-93574353".startswith("+91"))


# 22. Endswith: Check whether an email address ends with .com
print("google@gmail.com".endswith(".com"))


# 23. Membership: Check whether an email address contains @
email = "google@gmail.com"
print("@" in email)


# 24. Membership: Check whether a string contains a particular substring
print("in" in email)


# 25. Find: Find the first occurrence of a hyphen in a phone number
pno = "+91-935475677"
print(pno.find("-"))


# 26. IsAlpha: Check whether a string contains only alphabetic characters
country = "Korea"
print(country.isalpha())
