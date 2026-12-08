# section 11.14 - stamps
# 7 step process
# understand the problem: input = output = 
# step 3 pesusdocode 
#   Read the number of dollars from the user
#   convert dollars to pennies
#   First-class stamps = pennies // stamp price
#   Change = pennies - first-class stamps * stamp price
#   Print the number of first-class stamps
#   Print number of penny stamps (the change)
#
# 4 variables and constants all inigters we use
# 5 turn psuedocode into python
# 6 input and output
# 7 computations
# 8 three test cases

#zybooks uses 49 cent stamps. Create a constants for the thing we do know 
FIRST_CLASS_STAMP_PRICE = 49        #cents
PENNIES_PER_DOLLAR = 100

dollars = int(input("Enter number of dollars: "))

firstClassStamps = PENNIES_PER_DOLLAR * dollars // FIRST_CLASS_STAMP_PRICE
change = PENNIES_PER_DOLLAR * dollars - firstClassStamps * FIRST_CLASS_STAMP_PRICE
print("First class stamps %7d"% firstClassStamps)
print("Penny stamps %13d"% change)