#11.12 in and out put psrt 2 formtted output 
price = 1.21984797894790
quanity = 24
item = "Soda"

# unformatted vs formatted

print("unformatted", price)
print("Formatted:  %.2f" %price)

# field width right justified in 10 characters
print("[%10.2f]" % price)
#the basic spesfifics 
print("%d" % quanity)
print("%f" % price)
print("%s" % item)

#specifying field width and precision
print("[%5d]" % 24)
print("[%05d]" % 24)

#example several values at once use (), matched left to right ----
total = quanity * 1.25

#A neat table: left justify labels, right justify numbers
