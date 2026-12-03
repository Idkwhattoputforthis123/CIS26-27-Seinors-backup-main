# Andrew Conte December 3rd 2026 This program is creating an agent dossier using python strings.
# step 1 making the agent information
agentFirst = "Jake"
agentLast = "Miller"
agentNumber = 427
clearanceText = " 3 "
missionCity = "Washington"
missionNote = "The agent will go to Washington. Any information about Washington must be a secret."
secretSymbol = "🔒"
#step 2 make a secret banner
title = "TOP SECRET AGENT DOSSIER" 
border = "#"* (len(title) + 4)
print(border)
print("#" + title + " #")
print(border)

#step 3 making the codename and email
codeName = agentLast.upper() + "-" + str(agentNumber)
email = agentFirst.lower() + "." +agentLast.lower() + "@agency.gov"
fullName = agentFirst + " " + agentLast

print("Full Name " + fullName)
print("Codename: " + codeName)
print("Email: " + email)

# step 4 wirtting out initials and letters
initials = agentFirst[0] + agentLast[0]
lastLetter = agentLast[len(agentLast) - 1]
middleCharacter = codeName[len(codeName) // 2]

print("Initials: " + initials)
print("Last letter of last name: " + lastLetter)
print("Middle character of codename: " + middleCharacter)

#Step 5 clearance level changes
clearanceLevel = int(clearanceText)
nextLevel = clearanceLevel + 1

print("Current clearance level: " + str(clearanceLevel) + ". Next clearance level: " + str(nextLevel) + ".")
#step 6 encrypt the intials 
firstCode = ord(initials[0])
secondCode = ord(initials[1])

encryptedFirst = chr(firstCode + 1)
encryptedSecond = chr(secondCode + 1)

encryptedInitials = encryptedFirst + encryptedSecond

print("First initial code: " + str(firstCode))
print("Second initial code: " + str(secondCode))
print("Encrypted initials: " + encryptedInitials)

# step 7 redtacting words

redactedNote = missionNote.replace(missionCity, "[REDACTED]")

print("Mission Report: " + redactedNote)

#step 8 print esacape sequence
print("Handler's message:" "Trust no one outside the agency.")
print("File location: C:\\Agency\\Files\\" + codeName + ".txt")
print("Status: Mission approved.\nStatus: Waiting for orders.")

#step 9 print unicode symbols
print(secretSymbol + " Classified " + secretSymbol)
print("Unicode character code: " + str(ord(secretSymbol)))
# final step printing border
print(border)