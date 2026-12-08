# section 11.15 - bugs in silicon


# ----- the pentium FDIV test (1994) -------
#mathmateically this is exactly 0. 
# a correct processor gives 0; the flawed pentium returned 256.
x = 4195835
y = 3145727
result = x - (x / y) * y
print("4195835 - (4195835 / 3145727) * 3145727 =", result)
print("Formatted to 2 places %.2f"% result)

# normal roundoff is NOT a hardward but these tiny errors happen on every correct processor, because most decimals have no exact binary form
print("\n\nNormal roundoff is not a hardware bug")
print(0.1 + 0.2)
print("%.2f"% (0.1 + 0.2))
print(4.35 * 100) 

# scale of the problem
print("\n\nScale of problem")
REPLACEMENT_COST = 475000000    # dollars intel spent replacing chips
print("Intel's replacement cost: $%d"% REPLACEMENT_COST)
print("In millions: $%.0f million"% (REPLACEMENT_COST / 100000))