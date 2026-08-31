# Program to find the missing card number

# Input total number of cards
N = int(input("Enter total number of cards (N): "))

# Input N-1 card numbers
cards = list(map(int, input("Enter the remaining card numbers: ").split()))

# Calculate total sum of all cards from 1 to N
total_sum = N * (N + 1) // 2

# Calculate sum of given cards
given_sum = sum(cards)

# Missing card number
missing = total_sum - given_sum

# Output result
print("The missing card number is:", missing)