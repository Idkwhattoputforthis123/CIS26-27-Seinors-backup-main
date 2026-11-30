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
print