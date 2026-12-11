#11.22.1
# Number of millimeters per inch
MILLIMETERS_PER_INCH = 25.4

# Dimensions of letter-size paper in inches
WIDTH = 8.5
HEIGHT = 11

# Convert inches to mm
width_mm = WIDTH * MILLIMETERS_PER_INCH
height_mm = HEIGHT * MILLIMETERS_PER_INCH

# Display the dimensions
print("The width is", width_mm, "millimeters.")
print("The height is", height_mm, "millimeters.")
# 11.22.2
# Dimensions of letter-size paper
width = 8.5
height = 11

# Calculate the perimeter
perimeter = 2 * (width + height)

# Calculate the diagonal
diagonal = (width ** 2 + height ** 2) ** 0.5

# Display the results
print("Perimeter:", perimeter, "inches")
print("Diagonal:", diagonal, "inches")
#11.22.3
# Read a number input
number = float(input("Enter a number: "))

# Calculate the square, cube, and fourth power
square = number * number
cube = square * number
fourth_power = number ** 4

# Display the results
print("Square:", square)
print("Cube:", cube)
print("Fourth power:", fourth_power)
#11.22.4

# Prompt the user for two integers
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

# Calculate and display the results
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Average:", (num1 + num2) / 2)
print("Distance:", abs(num1 - num2))
print("Maximum:", max(num1, num2))
print("Minimum:", min(num1, num2))
#11.22.5

num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))

print(f"Sum:             {num1 + num2:5}")
print(f"Difference:      {num1 - num2:5}")
print(f"Product:        {num1 * num2:5}")
print(f"Average:         {(num1 + num2) / 2:5.2f}")
print(f"Distance:        {abs(num1 - num2):5}")
print(f"Maximum:         {max(num1, num2):5}")
print(f"Minimum:         {min(num1, num2):5}")
#11.22.6

# Ask the user to enter a measurement in meters
meters = float(input("Enter a measurement in meters: "))

# Convert meters to miles
miles = meters / 1609.34

# Convert meters to feet
feet = meters * 3.28084

# Convert meters to inches
inches = meters * 39.3701

# Display the converted measurements
print("Miles:", miles)
print("Feet:", feet)
print("Inches:", inches)
#11.22.7

# Import the math module
import math

# input to enter a radius
radius = float(input("Enter the radius: "))

# Calculate the area of the circle
circle_area = math.pi * radius ** 2

# Calculate the circumference of the circle
circumference = 2 * math.pi * radius

# Calculate the volume of the sphere
volume = (4 / 3) * math.pi * radius ** 3

# Calculate the surface area of the sphere
surface_area = 4 * math.pi * radius ** 2

# Display the results
print("Circle area:", circle_area)
print("Circle circumference:", circumference)
print("Sphere volume:", volume)
print("Sphere surface area:", surface_area)
#11.22.8

# Import the math module
import math

# input for the length and width of the rectangle
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

# Calculate the area of the rectangle
area = length * width

# Calculate the perimeter of the rectangle
perimeter = 2 * (length + width)

# Calculate the diagonal of the rectangle
diagonal = math.sqrt(length ** 2 + width ** 2)

# Display the results
print("Area:", area)
print("Perimeter:", perimeter)
print("Diagonal:", diagonal)
#11.22.9

# Define constants
PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25

# Ask the user for the payment amount in dollars
billValue = int(input("Enter bill value (1 = $1, 5 = $5, etc.): "))

# put input for additional quarters
quartersInserted = int(input("Enter number of quarters: "))

# Ask the user for the item price in pennies
itemPrice = int(input("Enter item price in pennies: "))

# Calculate the change due
changeDue = PENNIES_PER_DOLLAR * billValue + PENNIES_PER_QUARTER * quartersInserted - itemPrice

# Calculate the number of dollar coins
dollarCoins = changeDue // PENNIES_PER_DOLLAR

# Calculate the remaining change
changeDue = changeDue % PENNIES_PER_DOLLAR

# Calculate the number of quarters to return
quarters = changeDue // PENNIES_PER_QUARTER

# Display the change
print("Dollar coins: %6d" % dollarCoins)
print("Quarters:     %6d" % quarters)
#11.22.10

# Input the cost of a new car
carCost = float(input("Enter the cost of the new car: "))

# Input estimated miles driven per year
milesPerYear = float(input("Enter estimated miles driven per year: "))

# Input estimated gas price
gasPrice = float(input("Enter estimated gas price per gallon: "))

# Input efficiency in miles per gallon
milesPerGallon = float(input("Enter efficiency in miles per gallon: "))

# Input estimated resale value after five years
resaleValue = float(input("Enter estimated resale value after five years: "))

# Calculate total miles driven in five years
totalMiles = milesPerYear * 5

# Calculate gallons of gas used
gallonsUsed = totalMiles / milesPerGallon

# Calculate total cost of gas
gasCost = gallonsUsed * gasPrice

# Calculate total cost of owning the car
totalCost = carCost + gasCost - resaleValue

# Output the total cost
print("Total cost of owning the car for five years: $%.2f" % totalCost)
