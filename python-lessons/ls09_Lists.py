# A list stores multiple values in one variable

cars = ["Corvette", "Mustang", "Camry"]

print(cars[0])  # Lists start at index 0
cars[2] = "Civic"  # Change an item using its index
cars.append("Pizza Mobile")  # Add an item to the end

print(cars)
print("Number of cars:", len(cars))

# Loop through every item in the list
for car in cars:
    print(car)
