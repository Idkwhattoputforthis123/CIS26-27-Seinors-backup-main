# ========== 
# Script Name: doublingMoney.py
# Lesson : Algorithm design (Section 10.9)

# problem (from textbook)
#   you put 10000 dollars into an account that earns 5% intrest per year. How many years until the balance doubles

# Psedocode (my algorithm):
#   set year to 0, balance to 10000
#   While the balance is less then 20000
#       Add 1 to the year.
#       Set intrest rate to balance x 0.05.
#       Add the intrest to the balance.
#   Report year as answer.

# set year to 0 balance to 10000
year = 0
balance = 10000

#   While the balance is less then 20000

while balance < 20000:
    # add 1 to year
    #year = year + 1
    year += 1
    # set intrest rate to balance x 0.05
    intrest = balance * 0.05
    # add intrest to the balance
    balance = balance + intrest

# report year as the answer
print("Years to double", year)
print("Final Balance:", f"{balance:.2f}")
print("Hello World")