#seinor badge builder 💜
# program builds printable badge class with a few data hard coded

# step 1 store the data string literals and numbers
firstName = "Andrew"
lastName = "Conte"
gradYear = "2027"
program = "Computer and Information Science"
motto = "FIO - figure it out"
idText = "1234"

# step 2 build names with indexing, methods, and concentration

fullName = firstName + " " + lastName
initials = firstName[0] + lastName[0]
lastLetter = lastName[len(lastName) -1]

#username first initail + last name lowercase + last two digets of graduation year
# grad year - an initger right now needs to be converted not now but right now
yearText = str(gradYear)
username = (firstName[0] + lastName).lower() + yearText(-2) + yearText(-1)

# converting numbers to strings 
studentId = int(idText)
badgeNumber = studentId * 10 * 7
badgeLabel = "Badge #" + str(badgeNumber)

# step 4 adding character cods with ord and chr

firstCode = ord(initials[0])
nextLetter = chr(firstCode + 1)
secretCode = chr(ord(initials[0]) + 3 + chr(ord(initials[1])) + 3)
# print the badge 
title = "✩ Class of " + yearText + " ✩"
border = "=" *(len(program) + 15)

print(border)
print(title.upper())
print(border + "\n")

print("Name:     " + fullName.upper())
print("Initials " + initials + " (last letter of name:" + lastLetter + ")")
print("Program:  " + program)
print(badgeLabel)
print("Motto:   \"" + motto + "\"")
print(border)
print("Secre Code: " + secretCode + "\nCode for" + initials[0] + " is " +
      str(firstCode) + ",next letter is" + nextLetter)
print("saved to C://Badges//" + username + ".txt")
print("The star symbol as unicode code" + str(orn("✩")))
print("Name length " + str)

print("\n\n")