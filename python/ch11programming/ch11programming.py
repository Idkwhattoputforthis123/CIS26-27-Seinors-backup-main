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