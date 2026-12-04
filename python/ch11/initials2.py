## section 11.12 inputs and outputs part 1. user imput
#example reading text 
print("\n\n")
first = input("Enter your first name: ")
second = input("Enter your best frined's first name: ")

initals = first[0] + "&" + second[0]
print("initals", initals)

#ex 2 reading an intiger
userIput = input("how many bottles are you buying? ")
bottles = int(userIput)     #"6" to intiger 6

# ex 3 reading a float (one step version)
price = float(input("Price per bottle "))
total = bottles * price
print("total price: $", total)

# example 4 why conversion matters
a = input("type a number: ")
b = input("type another number next: ")
print("without converting", a + b)
print("After CONVERTING💜", int(a) + int(b))

