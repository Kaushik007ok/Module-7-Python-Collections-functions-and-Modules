# 2. List Operations 
# Q3. Write a Python program to add elements to a list using insert() and append().

# Creating an empty list
my_list = []

# Adding elements using append()
my_list.append(10)
my_list.append("Python")
my_list.append(3.14)

print("List after append:", my_list)

# Adding element using insert(position, value)
my_list.insert(1, "Hello")   # Insert at index 1
my_list.insert(0, True)      # Insert at index 0

print("List after insert:", my_list)
