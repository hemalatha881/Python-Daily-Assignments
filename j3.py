# Python list examples


# 1. Loop through values
for number in (1, 2, 3, 4, 5):
    print(number, end=" ")


# 2. Create lists
empty = []
empty_list = list()

letters = list("python")
numbers = list(range(5))

print(empty)
print(empty_list)
print(letters)
print(numbers)


# 3. Create and access nested lists
matrix = [
    ["a", "b", "c"],
    ["e", "f", "g", "h"],
]

lst = [2, 3, 4, 5.6, 6, 6]

print(matrix)
print(lst[3])
print(matrix[0][1])
print(matrix[-2][-3])


# 4. Slice a list
print(lst[0:3])
print(lst[0:])
print(lst[:3])


# 5. Unpack a list
first, *details, last = lst
print(first)
print(details)
print(last)


# 6. Find list values
print(lst.index(3))
print(lst.count(6))


# 7. Add values to a list
lst.append(8)
print(lst)

lst.insert(0, 88)
print(lst)


# 8. Add values to a nested list
matrix.append(["x", "y", "z"])
print(matrix)

matrix[0].append("z")
matrix[0].insert(0, "g")
print(matrix)


# 9. Remove values from a list
lst.remove(3)
lst.remove(6)
print(lst)

removed_value = lst.pop(2)
print(removed_value)
print(lst)


# 10. Change values in a list
lst[3] = 8
print(lst)

matrix[0][0] = "hema"
print(matrix)


# 11. Sort lists
letters = ["c", "a", "b"]

letters.sort(reverse=True)
print(letters)

matrix[1].sort(reverse=True)
print(matrix)

sorted_letters = sorted(letters)
print(sorted_letters)

reversed_letters = list(reversed(letters))
print(reversed_letters)


# 12. Copy lists
copy_of_letters = letters

print(letters is copy_of_letters)
copy_of_letters[0] = "h"
print(letters)

letters_copy = letters.copy()

print(letters is letters_copy)
letters_copy[0] = "h"
print(letters)
print(letters_copy)


# 13. Deep-copy nested lists
import copy

matrix_copy = copy.deepcopy(matrix)

print(matrix is matrix_copy)
matrix.pop()
print(matrix)
print(matrix_copy)


# 14. Check identity of list items
print(letters is copy_of_letters)
print(letters[0] is copy_of_letters[0])
