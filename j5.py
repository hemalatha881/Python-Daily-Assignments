# ==================== SETS ====================

# Creating two sets
a = {1, 2, 3, 4}
b = {5, 3, 5, 4, 6}

# Union – Combines all unique elements
print(a.union(b))
print(a | b)

# Intersection – Returns common elements
print(a.intersection(b))
print(a & b)

# Difference – Returns elements present in the first set but not the second
print(a.difference(b))
print(a - b)
print(b - a)

# Symmetric Difference – Returns elements that are not common
print(a.symmetric_difference(b))
print(a ^ b)

# Subset – Checks whether all elements of a are present in b
a = {3, 4}
b = {5, 3, 5, 4, 6}
print(a.issubset(b))
print(a <= b)

# Superset – Checks whether b contains all elements of a
print(b.issuperset(a))
print(b >= a)

# Disjoint – Checks whether two sets have no common elements
print(a.isdisjoint(b))

# Proper Subset and Superset
print(a < b)
print(b > a)

# Add – Adds one element
a.add(10)
print(a)

# Update – Adds multiple elements
a.update([20, 30])
print(a)

# Remove – Removes an element (raises error if not found)
a.remove(20)
print(a)

# Discard – Removes an element (no error if not found)
a.discard(100)
print(a)

# Pop – Removes an arbitrary element
a.pop()
print(a)

# Copy – Creates a copy of the set
c = a.copy()
print(c)

# Clear – Removes all elements
a.clear()
print(a)


# ==================== DICTIONARIES ====================

# Creating a dictionary using key-value pairs
dt = {
    'a': 19,
    'b': 45,
    'c': 5
}

# Accessing the dictionary
print(dt)

# Accessing values using keys (not indexes)
# print(dt[1])  # KeyError
print(dt['a'])

# Updating an existing value
dt['a'] = 56
print(dt)

# Get – Returns the value or a default value if key is missing
print(dt.get('d', 'unknown'))

# Keys – Returns all keys
print(dt.keys())

# Values – Returns all values
print(dt.values())

# Items – Returns all key-value pairs
print(dt.items())

# Iterating through dictionary keys
for key in dt:
    print(key, dt[key])

# Iterating through keys and values
for key, value in dt.items():
    print(key, value)

# Adding a new key-value pair
dt['j'] = 91
print(dt)

# Updating an existing value
dt['c'] = 7
print(dt)

# Update – Adds or updates multiple key-value pairs
dt.update({'a': 67})
print(dt)

# Pop – Removes the specified key
dt.pop('c')
print(dt)

# Popitem – Removes the last inserted key-value pair
dt.popitem()
print(dt)

# Setdefault – Returns the value if key exists; otherwise inserts it
dt.setdefault('d', 100)
print(dt)

# Copy – Creates a copy of the dictionary
new_dt = dt.copy()
print(new_dt)

# Fromkeys – Creates a dictionary using given keys and a common value
keys = ['x', 'y', 'z']
new_dict = dict.fromkeys(keys, 0)
print(new_dict)

# Membership – Checks whether a key exists
print('a' in dt)
print('z' not in dt)

# Length – Returns the number of key-value pairs
print(len(dt))

# Delete – Removes a specified key-value pair
del dt['b']
print(dt)

# Clear – Removes all key-value pairs
dt.clear()
print(dt)