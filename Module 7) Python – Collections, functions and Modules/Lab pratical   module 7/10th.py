# 6. Dictionaries 
# Write a Python program to access values using dictionary keys.

# Dictionary with 6 key-value pairs
employee = {
    "id": 501,
    "name": "jay",
    "department": "IT",
    "designation": "Developer",
    "salary": 45000,
    "location": "Udaipur"
}

# Accessing values using keys
print("Employee ID:", employee.get("id"))
print("Employee Name:", employee.get("name"))
print("Department:", employee.get("department"))
print("Designation:", employee.get("designation"))
print("Salary:", employee.get("salary"))
print("Location:", employee.get("location"))
