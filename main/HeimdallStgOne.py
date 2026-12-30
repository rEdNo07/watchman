#The goal is to get it to take an input, process it, and respond back. 
#This will essentially be a big if-else statement.

import json
from pprint import pprint
import sys
import functions

activeUser = None


print("Hello, I'm Heimdall. Welcome.")
print("Who are you?")


while activeUser == None:
    id_name = input("Enter your UID: ")
    activeUser = functions.nameConfirmation(id_name)

conversationEnd = False

while (conversationEnd == False):
    if functions.queryHandler(input("What's your querey:"), activeUser) == True:
        conversationEnd = True




















# with open("data/users.JSON", "r") as file:
#     user = json.load(file)

# pprint(user["users"][0], width = 40)
