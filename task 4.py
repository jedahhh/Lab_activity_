# Task 4: The Movie Ticket Price Decider

# Get input (or assign values directly)

age = int(input("Enter your age: "))

is_student_input = input("Are you a student? (True/False): ")

# Convert string input to boolean

is_student = is_student_input.lower() == "true"

base_price = 12

discount = 0

if age >= 65:

    discount = 4

elif age <= 12:

    discount = 3

elif is_student:

    discount = 2

final_price = base_price - discount

print(f"Age: {age}")

print(f"Is student? (True/False): {is_student}")

print(f"Your ticket price is ${final_price}.")