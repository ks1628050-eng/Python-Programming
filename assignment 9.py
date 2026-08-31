#360 degree in 12 hours --> 30 degree per hour
#that is 0.5 degree per minute
#and 1/120 degree per second

hour = int(input("Enter hours: "))
minute = int(input("Enter minutes: "))
second = int(input("Enter seconds: "))

angle = 30 * hour + 0.5 * minute + (1/120) * second
print("The angle of hour hand with respect to 12 o'clock is:", angle, "degrees")