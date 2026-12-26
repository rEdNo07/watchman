#The goal is to get it to take an input, process it, and respond back. 
#This will essentially be a big if-else statement.
import sys

print("Hello, I'm Heimdall. Welcome.")
conversationEnd = False

while (conversationEnd == False):
    text = input("What's your querey:")
    print("you said:" + text)
    
    if (text == ""):
        print("I'm waiting...")
    elif (text == "Name?"):
        print("I'm Heimdall, the goat. " \
        "I was made by Christopher Moulton. " \
        "Got anymore questions?")
    elif (text == "Joe?"):
        print("Mama.")
    elif(text == "What can you do?"):
        print("For now, my responses are predetermined. " \
        "Assuming you're reading my code, you can see how I respond.")
    elif(text == "end convo"):
        print("I'll be here, when you're ready to talk again.")
        conversationEnd = True
    else:
        print("Invalid Command...")

    
