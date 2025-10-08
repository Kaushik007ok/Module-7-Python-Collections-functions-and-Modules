#  Working with Dictionaries
# Write a Python program to merge two lists into one dictionary using a loop.

# Two lists
keys = ["id", "name", "department", "salary"]
values = [101, "Amit", "IT", 45000]

# Empty dictionary
employee = {}

# Merging lists into dictionary using loop
for i in range(len(keys)):
    employee[keys[i]] = values[i]

print("Merged Dictionary:", employee)
