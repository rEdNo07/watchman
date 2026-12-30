import json


def nameConfirmation(id_name):

    if id_name == "":
        print("I'm waiting...")
        return False
    else:
        print(id_name + " is confirmed. Verifying...")

        with open('data/users.JSON', 'r') as file:
            user = json.load(file)

            for i in user["users"]:
                if i["id"] == id_name:
                    print("User found. Welcome, " + i["name"] + ".")
                    return True
                
                else:
                    print("User not found. Please try again.")
                    return False


        

