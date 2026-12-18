# Python examples for combining lists and processing data


# 1. Combine lists
letters = ["a", "b", "c"]
numbers = [1, 2, 3, 4]

combined = letters + numbers
print(combined)

nested = [letters, numbers]
print(nested)


# 2. Extend a list with values from another list
numbers.extend(letters)
print(letters)
print(numbers)


# 3. Pair values with zip
paired = list(zip(letters, numbers))
print(paired)

three_lists = list(zip(letters, numbers, "hi"))
print(three_lists)


# 4. Add indexes to a list with enumerate
print(list(enumerate(letters)))
print(list(enumerate(letters, start=1)))

for index, value in enumerate(letters):
    print(index, value)


# 5. Reverse and transform values
print(list(reversed(letters)))
print(list(map(str.upper, letters)))


# 6. Convert values to integers
numeric_values = ["1", "2", "3", None, "", False]

# Keep empty and missing values as None instead of raising an error.
converted = list(
    map(
        lambda value: int(value) if value not in (None, "") else None,
        numeric_values,
    )
)
print(converted)


# 7. Filter values
print(list(filter(None, numeric_values)))

items = ["sql", "123", "python", "45"]
print(list(filter(str.isalpha, items)))


# 8. Use lambda functions
multiply = lambda x: x * 2
print(multiply(3))

add = lambda x, y: x + y
print(add(2, 3))

check = lambda x: x in "python"
print(check("n"))


# 9. Transform and filter with lambda functions
prices = ["$23.34", "$345", "$37"]
numbers_to_filter = [23, 123, 45]

converted_prices = list(
    map(lambda price: float(price.replace("$", "")), prices)
)
print(converted_prices)

filtered_numbers = list(
    filter(lambda number: number > 100, numbers_to_filter)
)
print(filtered_numbers)


# 10. Clean domain names with list comprehension
domains = [
    "www.google.com",
    "openai.com",
    "localhost",
    "www.data.com",
]

cleaned = [
    domain.lower().replace("www.", "")
    for domain in domains
    if "." in domain
]
print(cleaned)
