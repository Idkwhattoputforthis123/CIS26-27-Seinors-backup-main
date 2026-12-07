# section 11.13 - how writing simple programs
# 7 step process
# understand the problem: input = still values, item price, quantity, output = total price
# work an example by hand 2.25 item = 2.75 change
# step 3 pesusdocode 
# change due = 100 x bill value - item price in pennies
# dollar coins = change due // 100
# change due = change due % 100
# quaters = change due // 25

# 4 variables and constants all inigters we use
# 5 turn psuedocode into python
# 6 input and output
# 7 computations

billValue = int(input("Enter bill value (1 = $1 bill, 5 = $5 bill etc.): "))
itemPrice = int(input("Enter your item price in pennnies"))

# computations
changeDue = PENNIES_PER_DOLLAR * billValue - itemPrice
dollarCoins = changeDue // PENNIES_PER_DOLLAR
changeDue = changeDue % PENNIES_PER_QUATER

#output
print("Dollar Coins" )

