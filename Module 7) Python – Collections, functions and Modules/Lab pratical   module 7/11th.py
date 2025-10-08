#  Working with Dictionaries
#  Write a Python program to update a value in a dictionary.

# Creating a dictionary
student = {
    "name": "Ravi",
    "age": 20,
    "course": "BCA",
    "city": "kasmir"
}

print("Original Dictionary:", student)

# Updating a value
student["city"] = "Ahmedabad"     # Updating city
student["age"] = 21              # Updating age

print("Updated Dictionary:", student)
