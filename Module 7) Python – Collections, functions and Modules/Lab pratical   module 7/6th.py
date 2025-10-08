# 3. Working with Lists
# Q6.Write a Python program to sort a list using both sort() and sorted().

# Creating a list
numbers = [45, 12, 89, 33, 7, 56]

print("Original List:", numbers)

# Using sort() - modifies the original list
numbers.sort()
print("List after sort():", numbers)

# Using sorted() - returns a new sorted list, original remains unchanged
numbers2 = [45, 12, 89, 33, 7, 56]
sorted_list = sorted(numbers2)

print("Original List after sorted():", numbers2)
print("New Sorted List using sorted():", sorted_list)
