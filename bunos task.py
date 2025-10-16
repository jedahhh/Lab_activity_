# Challenge Problem: Shipping Cost Calculator with Rules

# Get input

weight = float(input("Weight (lbs): "))

destination = input("Destination (domestic/international): ").lower()

membership = input("Membership (standard/premium): ").lower()

# Constants

base_cost = 10

overweight_fee = 5

international_multiplier = 2

premium_discount = 0.20

# Calculate initial cost

total_cost = base_cost

if weight > 20:

    total_cost += overweight_fee

# Apply international surcharge (unless premium)

if destination == "international" and membership != "premium":

    total_cost *= international_multiplier

# Apply premium discount

if membership == "premium":

    total_cost *= (1 - premium_discount)

# Format the final cost to two decimal places

final_cost = round(total_cost, 2)

# Build details string

details = f"Base \({base_cost}"

if weight > 20:

    details += f" + Overweight \){overweight_fee}"

if destination == "international" and membership != "premium":

    details += ", International fee applied"

elif destination == "international" and membership == "premium":

    details += ", International fee waived"

if membership == "premium":

    details += f", Premium {premium_discount*100}% discount applied"

# Print the output

print(f"Final Shipping Cost: ${final_cost}")

print(f"(Details: {details}.)")