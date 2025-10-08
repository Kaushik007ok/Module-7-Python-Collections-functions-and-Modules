# 2. List Operations 
# Q4.Write a Python program to remove elements from a list using pop() and remove().

# Creating a list
my_list = [10, 20, 30, 40, 50]

print("Original List:", my_list)

# Removing element using remove(value)
my_list.remove(30)   # Removes the first occurrence of 30
print("After remove(30):", my_list)

# Removing element using pop(index)
my_list.pop(2)       # Removes element at index 2
print("After pop(2):", my_list)

# Removing last element using pop()
my_list.pop()
print("After pop():", my_list)
