SLICES_PER_PIZZA = 8
TAX_RATE = 0.08
PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25
PENNIES_PER_DIME = 10
PENNIES_PER_NICKEL = 5

#input
host = input("Who is hosting the party? ")
guests = int(input("How many people are coming? "))
slicesEach = int(input("How many slices will each guest eat? "))
pizzaPrice = float(input("How much does one pizza cost? $"))
cashGiven = int(input("How much cash is the host paying with(whole dollars)? $"))

#pizza math
slicesNeeded = guests * slicesEach
pizzas = slicesNeeded // SLICES_PER_PIZZA
leftover = slicesNeeded % SLICES_PER_PIZZA
if leftover > 0:  # can't buy individual slices
    pizzas = pizzas + 1
extraSlices = pizzas * SLICES_PER_PIZZA - slicesNeeded

#money math
priceCents = int(pizzaPrice * PENNIES_PER_DOLLAR + 0.5)
subtotal = priceCents * pizzas
tax = int(subtotal * TAX_RATE + 0.5)
total = subtotal + tax
change = cashGiven * PENNIES_PER_DOLLAR - total

#change breakdown
dollars = change // PENNIES_PER_DOLLAR
coins = change % PENNIES_PER_DOLLAR
quarters = coins // PENNIES_PER_QUARTER
coins = coins % PENNIES_PER_QUARTER
dimes = coins // PENNIES_PER_DIME
coins = coins % PENNIES_PER_DIME
nickels = coins // PENNIES_PER_NICKEL
pennies = coins % PENNIES_PER_NICKEL

#output
print()
print("PIZZA PARTY PLAN FOR", host.upper())
print("==================================")
print("People:", guests)
print("Slices requied: ", slicesNeeded)
print("Pizzas that need to be ordered: ", pizzas)
print("Extra slices: ", extraSlices)
print("----------------------------------")
print("Subtotal: $%.2f" % (subtotal / 100))
print("Tax (8%%): $%.2f" % (tax / 100))
print("Total: $%.2f" % (total / 100))
print("Paid: $%.2f" % cashGiven)
print("Change: $%.2f" % (change / 100))
print()
print("Give back:", dollars, "Dollars,", quarters, "Quarters,", dimes, "Dimes,", nickels, "Nickels,", pennies, "Pennies")