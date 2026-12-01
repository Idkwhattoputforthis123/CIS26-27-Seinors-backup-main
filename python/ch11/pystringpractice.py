##
# chapter 11.0 - 11.11
# string character values escape sequences and unicode.
##

# =========================================
# PART string literals and lengths (11.8)
# =========================================
print("------ Part 1: String literals and lengths")
greeting = "Hello"
reply = 'Hi there'
message = 'he said "Hello"'
contractions = "It's Friday"

print(greeting)
print(reply)
print(message)
print(contractions)

print(len("world!"))         #6 characters
empty = ""
print(len(empty))           #0 = empty string
print(len(" "))

# part 2 concatination 

print("\n ------ part 2 concatination and repitition -----")
firstName = "Paul"
lastName = "Vile"
print(firstName + lastName)
print(firstName + " " + lastName)

equals = "=" * 30
print(equals)

print("Echo. . ." * 5)
print("ab" + "dc")
print("cat" + " " + "dog")

# part 3 converting between numbers and strings (11.8)

print("\n ------------ part 3: converting between numbers and strings")

agentId = 1729
name = "Agent" + str(agentId)
print(name)

team = str(49) + "ers"
print(team)

price = float("17.29")   #intiger to text
count = int("42")       #text to intitger
print(price + 1)
print(count + 135)
print(int("17"))
print(int("45") * float("1.5"))

print("hwy" + str(72))           

print("\nWhat if data is stored wrongly.")
# print(int("40"))

#part 4 strings and characters indexing
print("\n----- strings and characters indexing")
# s h a y d e n
# 0 1 2 3 4 5 6

name = input("What is your first name")
first = name[0]
second = name[1]
last = name [len(name) - 1]
print("First letter: " + first + " Second letter: " + second + " last letter " + last)

word = input("First name? ")
middle = word[len(word) // 2]
print(middle)

destination = "Eifile Tower"
print(destination[0] + " " + destination [7])

name = "Ryan"
print(name[len(name) - 1])      # index error