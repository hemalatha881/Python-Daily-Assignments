
# ==================================================
# PYTHON PRACTICE: NUMBERS, VALIDATION & CONDITIONS
# ==================================================


# 1. WORKING WITH NUMBERS
# Question: How can we round numbers and find
# the nearest upper or lower integer?

import math

p = 1.3
r = 1.5

print(round(p))          # Rounds to the nearest integer
print(round(r))          # Rounds 1.5 to the nearest even integer
print(math.ceil(p))      # Rounds up to the next integer
print(math.floor(r))     # Rounds down to the previous integer
print(round(34.567, 2))  # Rounds to 2 decimal places
print(math.trunc(34.567)) # Removes decimal part


# 2. GENERATING RANDOM NUMBERS
# Question: How can we generate random numbers?

import random

print(random.randint(1, 6))       # Random number between 1 and 6 (dice)
print(random.randint(10000, 50000)) # Random number between 10000 and 50000


# 3. VALIDATION
# Question: How can we check the data type and
# whether a float contains a whole number?

v = 9.0
print(v.is_integer())  # True: 9.0 has no fractional part

v1 = 9.2
print(v1.is_integer()) # False: 9.2 has a fractional part

print(isinstance(v, int))   # False: v is a float
print(isinstance(v, float)) # True: v is a float


# 4. ANY() AND ALL()
# Question: How can we check whether at least one
# or all values are True?

name = ""
id = 12

print(any([name, id]))  # True: at least one value is truthy
print(all([name, id]))  # False: empty string is falsy


# 5. COMPARISON AND LOGICAL OPERATORS
# Question: How can we compare values and combine conditions?

print(3 > 2)       # True
print(not 3 > 2)   # False: reverses the result

print(2 > 3 < 4)   # False: equivalent to 2 > 3 and 3 < 4
print(2 < 3 < 4)   # True: both comparisons are True
print(2 > 3 > 4)   # False: both comparisons are not True


# 6. IDENTITY OPERATORS: is AND ==
# Question: What is the difference between is and ==?

a = 10
b = 10

print(a is b)  # Checks whether both refer to the same object
print(a == b)  # Checks whether both values are equal
print(10 is b) # Checks object identity (use == for value comparison)


# 7. REVERSING A NUMBER USING STRING SLICING
# Question: How can we reverse a number and
# separate its digits using a hyphen?

num = 7536
n = str(num)       # Converts the number into a string
y = n[::-1]        # Reverses the string
print("-".join(y)) # Joins digits with hyphens


# 8. REVERSING A NUMBER USING A WHILE LOOP
# Question: How can we reverse a number without
# converting it into a string?

num = 3456
no = num           # Stores the original number
rev = 0

while num > 0:
    n = num % 10       # Extracts the last digit
    rev = rev * 10 + n # Adds the digit to the reversed number
    num //= 10         # Removes the last digit

print(rev)

# Checks whether the original number is a palindrome
if rev == no:
    print("Palindrome")
else:
    print("Not a palindrome")


# 9. INLINE IF-ELSE (TERNARY OPERATOR)
# Question: How can we write a simple if-else
# condition in a single line?

score = 56

x = "Pass" if score > 50 else "Fail"
print(x)


# 10. MATCH-CASE STATEMENT
# Question: How can we execute different blocks
# of code based on a country's name?

country = "united states"

match country:
    case "united states":
        print("US")
    case "india":
        print("IN")
    case "egypt":
        print("EG")
    case _:
        print("Unknown country")  # Default case
