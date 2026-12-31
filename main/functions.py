import json
import os
import commands
import time
import sys
sys.path.append(".")
import helpers.gemini as gemini

# def loadHeimdall():
#     with open('data/heimdall.JSON', 'r') as file:
#         return json.load(file)


# def loadMemory():
#     with open('data/memory.JSON', 'r') as file:
#         return json.load(file)

# def loadUsers():
#     with open('data/users.JSON', 'r') as file:
#         return json.load(file)


def nameConfirmation(id_name):

    if id_name == "":
        print("I'm waiting...")
        return None
    else:
        print(id_name + " is confirmed. Verifying...")

        with open('data/users.JSON', 'r') as file:
            user = json.load(file)

            for i in user["users"]:
                if i["id"] == id_name:
                    print("User found. Welcome, " + i["name"] + ".")
                    
                    print("The Bifrost is open.")
                    
                    return i["name"]
                
            else:
                print("User not found. Please try again.")
                return None



def whoareyou(activeUser):

    print("Checking your identity...")
    
    if activeUser == "Christopher Moulton":
        print("Your name is " + activeUser + ", you made me. (Fun fact)")
    else:
        print("Your name is " + activeUser + ".")



def endConvo():
    print("I'll be here, when you're ready to talk again.")



def whoami():
    with open('data/heimdall.JSON', 'r') as file:
        heimdall = json.load(file)
   
    print("I am " + heimdall["info"][0]["name"] + " " + heimdall["info"][0]["version"] +", created by " + heimdall["info"][0]["creator"] + ".")



def noteHandler(text, activeUser):
    print("I'll make a note of that.")
    
    timestamp = time.strftime("%Y-%m-%d-%H:%M:%S")
    
    with open('data/heimdall.JSON', 'r') as file:
        heimdall = json.load(file)
    
    text = text.removeprefix(heimdall["commandCheck"]["checkNote"][0]).strip()
    
    with open('data/memory.JSON', 'r') as file:
        notes = json.load(file)
    
    notes["memories"].append({
        "timestamp": timestamp,
        "user": activeUser,
        "text": text  
    })
    
    with open('data/memory.JSON', 'w') as file:
        json.dump(notes, file, indent=4) 
    print("Note saved.")



def noteRetriever(activeUser):
    with open('data/memory.JSON', 'r') as file:
        notes = json.load(file)

    user_notes = [note for note in notes["memories"] if note["user"] == activeUser]
    if user_notes:
        print("Your notes:")
        for note in user_notes:
            print(f"{note['timestamp']}: {note['text']}")
    else:
        print("You have no notes.")



def geminiHandler(text, activeUser):
    text = text.removeprefix("/gemini").strip()
    if (text == ""):
        print("No message provided for Gemini, please provide a message.")
        return
    else:
        print(f"Sending message to Gemini: {text}")
        print("Gemini said: " + gemini.askGemini(text))



def queryHandler(text, activeUser):
    
    with open('data/heimdall.JSON', 'r') as file:
        heimdall = json.load(file)
    text = text.lower()
        
    if (text == ""):
        print("I'm waiting...")

    
    elif (text in heimdall["commandCheck"]["checkHeimdall"]):
        whoami()

    
    elif (text in heimdall["commandCheck"]["checkUser"]):
        whoareyou(activeUser)

   
    elif(text in heimdall["commandCheck"]["checkWhatCanYouDo"]):
        print("For now, my responses are predetermined. " \
        "Assuming you're reading my code, you can see how I respond.")

    
    elif(text in heimdall["commandCheck"]["checkCya"]):
        endConvo()
        return True
    
    elif(text.startswith(heimdall["commandCheck"]["checkNote"][0])):
        noteHandler(text, activeUser)

    elif(text in heimdall["commandCheck"]["returnNote"]):
        noteRetriever(activeUser)

    elif(text.startswith("/gemini")):
        geminiHandler(text, activeUser)

    elif(text in heimdall["commandCheck"]["timeCheck"]):
        print("The current time is: " + time.strftime("%H:%M:%S"))

    elif(text in heimdall["commandCheck"]["dateCheck"]):
        print("The date is: " + time.strftime("%Y-%m-%d"))
    
    elif(text == "forcehardend"):
        print("Hard end command received.")
        return True
    
    else:
                print("Invalid Command...")
                return False

