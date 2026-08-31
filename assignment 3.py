import random

# Generate a random float between 0.0 and 1.0
random_float = random.random()

print(f"The random float is: {random_float}")

#generate a random integer between 1 and 10
random_number = random.randint(1, 10)
print(f"The random number is: {random_number}")

#generate a random number
#randam.randrage(start,stop[,step])
randam_no2 = random.randrange(1,10)
print(f"the randam no2 is :  {randam_no2}")

"""generate a randam 
random.uniform"""
random_no3 = random.uniform(1.5,4.5)
print(f"the random_no3 is : {random_no3}")
