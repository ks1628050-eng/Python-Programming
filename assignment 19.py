#19. A timestamp is three numbers: a number of hours, minutes and seconds. Given two timestamps, calculate how many seconds is between them. The moment of the first timestamp occurred before the moment of the second timestamp.

h1 = int(input("Enter hours of first timestamp: "))
m1 = int(input("Enter minutes of first timestamp: "))
s1 = int(input("Enter seconds of first timestamp: "))

# Input second timestamp
h2 = int(input("Enter hours of second timestamp: "))
m2 = int(input("Enter minutes of second timestamp: "))
s2 = int(input("Enter seconds of second timestamp: "))

# Convert both times to seconds
time1 = h1 * 3600 + m1 * 60 + s1
time2 = h2 * 3600 + m2 * 60 + s2

# Calculate difference
difference = time2 - time1

# Display result
print("Number of seconds between timestamps:", difference)

