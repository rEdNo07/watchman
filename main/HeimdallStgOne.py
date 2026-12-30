#The goal is to get it to take an input, process it, and respond back. 
#This will essentially be a big if-else statement.
# import sys

# print("Hello, I'm Heimdall. Welcome.")
# conversationEnd = False

# while (conversationEnd == False):
#     text = input("What's your querey:")
#     print("you said:" + text)
#     text = text.lower()
    
#     if (text == ""):
#         print("I'm waiting...")
#     elif (text == "name?"):
#         print("I'm Heimdall, the goat. " \
#         "I was made by Christopher Moulton. " \
#         "Got anymore questions?")
#     elif (text == "joe?"):
#         print("Mama.")
#     elif(text == "what can you do?"):
#         print("For now, my responses are predetermined. " \
#         "Assuming you're reading my code, you can see how I respond.")
#     elif(text == "end convo"):
#         print("I'll be here, when you're ready to talk again.")
#         conversationEnd = True
#     else:
#         print("Invalid Command...")

    


# This is the end of the conversation loop. The program will exit after the user types "end convo".
#Stage one is complete. The program now takes input, processes it, and responds accordingly.
# We must redo this, and incorperate JSON files for more actions.

import json
from pprint import pprint
import sys
import functions

nameConfirmed = False


print("Hello, I'm Heimdall. Welcome.")
print("Who are you?")


while nameConfirmed == False:
    id_name = input("Enter your UID: ")
    nameConfirmed = functions.nameConfirmation(id_name)

print("Hello, I'm Heimdall.")
conversationEnd = False

while (conversationEnd == False):
    text = input("What's your querey:")
    text = text.lower()
    
    if (text == ""):
        print("I'm waiting...")
    elif (text == "name?"):
        print("I'm Heimdall, the goat. " \
        "I was made by Christopher Moulton. " \
        "Got anymore questions?")
    elif (text == "joe?"):
        print("Mama.")
    elif(text == "what can you do?"):
        print("For now, my responses are predetermined. " \
        "Assuming you're reading my code, you can see how I respond.")
    elif(text == "end convo"):
        print("I'll be here, when you're ready to talk again.")
        conversationEnd = True
    else:
        print("Invalid Command...")

conversationEnd = False




















# with open("data/users.JSON", "r") as file:
#     user = json.load(file)

# pprint(user["users"][0], width = 40)
