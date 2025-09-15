# Jomikael Ruiz
# CSPC 3400
# game3.py
# Mar 9th, 2025

import sys
import json
import re

# Player class to store information
class Player:
    # constructor that initializes all member data
    def __init__(self, currentRoom, health = 40):
        self.health = 100
        self.inventory = []
        self.currentRoom = currentRoom
    
    # updates player's location
    def setCurrRoom(self, nextRoom):
        self.currentRoom = nextRoom
        
    # prints all items in the players inventory
    def getInventory(self):
        print("\n")
        if(len(self.inventory) == 0):
            print("You have an empty inventory")
            return
        print("You have the following items in your inventory: ")
        for item in self.inventory:
            print(item)

    # searches inventory for a specific item, and returns an error code on failure
    def getItem(self, name):
        for item in self.inventory:
            if item.id.upper() == name:
                return item
        
        return -1
        
    # returns the players current room
    def getCurrentRoom(self):
        return self.currentRoom

        
# Enemy class that allows for combat between player and NPC        
class Enemy:
    # constructor for the enemy class
    def __init__(self, name, health, damage, description):
        self.name = name
        self.health = health
        self.damage = damage
        self.description = description
        self.interactions = []
    
    # adds interactions for each enemy
    def addInteraction(self, verb):
        self.interactions.append(verb)
        
    # stringify method that allows Enemy to be printed
    def __str__(self):
        return str(self.name) + " health: " + str(self.health) + ", damage: " + str(self.damage)
    
# Door class that handles entrances into other rooms
class Door:
    # Constructor method that initializes member data
    def __init__(self, name, origin, goingTo):
        self.name = name
        self.origin = origin
        self.goingTo = goingTo
        self.isOpen = False
        self.interactions = []
    
    # adds interaction verb into its data
    def addInteraction(self, verb):
        self.interactions.append(verb)
    
    # stringify method that allows Door to be printed
    def __str__(self):
        return str(self.name)
        
# Room class that stores all information about a specific dungeon/vault room
class Room:
    # constructor for Room that initializes all member data
    def __init__(self, name, description, north = None, south = None, east = None, west = None, requirement = None):
        self.name = name
        self.objects = []
        self.doors = []
        self.enemies = []
        self.description = description
        self.north = north
        self.south = south
        self.east = east
        self.west = west
        self.requirement = requirement
    
    # stringify method that allows room to be printed
    def __str__(self):
        return str(self.name)
    
    # prints the description of the room
    def printDescription(self):
        print(self.description)
    
    # adds a specific object into the room
    def addObject(self, item):
        self.objects.append(item)
        
    # adds an enemy into the room
    def addEnemy(self, item):
        self.enemies.append(item)
        
    # prints all interactive objects, including doors and enemies within the room
    def printAllObjects(self):
        for object in self.objects:
            print(object.getPreview())
        
        for door in self.doors:
            print(door)
        
        for enemy in self.enemies:
            print(enemy)
    
    # prints a specific object's description from the room
    def printObjectDescription(self, name):
        for obj in self.objects:
            if obj.id.upper()  == name:
                print(obj.description)
                return
        return -1
    
    # searches the list for an object and returns an error code otherwise
    def getObject(self, name):
        for obj in self.objects:
            if obj.id.upper()  == name:
                return obj
        return -1
    
    # searches the list for a door and returns an error code otherwise
    def getDoor(self, name):
        for door in self.doors:
            if door.name.upper() == name:
                return door
        return -1
    
    # searches the list for a enemy and returns an error code otherwise
    def getEnemy(self, name):
        for enemy in self.enemies:
            if enemy.name.upper() == name:
                return enemy
        return -1
    
    # removes a specific object from the room
    def removeObject(self, name):
        for obj in self.objects:
            if obj.id.upper()  == name:
                self.objects.remove(obj)
    
# Object class that represents all interactive elements of the game
class Object:
    # constructor method that initializes all member data
    def __init__(self, objid, type, description, damage = None, healing = None):
        self.id = objid
        self.type = type
        self.description = description
        self.damage = damage
        self.healing = healing
        self.interactions = []
        
    # stringify method that returns object data based on the type
    def __str__(self):
        if self.damage != None:
            return str(self.id) + ": " + str(self.type) + " with " + str(self.damage) + " DPS" + "\n" + str(self.description)
        elif self.healing != None:
            return str(self.id) + ": " + str(self.type) + " with " + str(self.healing) + " healing" + "\n" + str(self.description)
        else:
            return str(self.id) + ": " + str(self.type) + "\n" + str(self.description)
    
    # method to get the objects name
    def getPreview(self):
        return str(self.id)
    
    # method to add a verb to an objects interaction
    def addInteraction(self, verb):
        self.interactions.append(verb)
    
    # initializes a weapon's damage
    def setDmg(self, damage):
        self.damage = damage
        
    # initializes an item's healing value
    def setHealing(self, healing):
        self.healing = healing
        

def parseGameFile(fileName):
    gameRooms = []
    contents = open(fileName)
    contents = json.load(contents)
    for room in contents:
        description = contents[room]["description"]
        north = contents[room]["north"] if contents[room]["north"] != "n/a" else None
        south = contents[room]["south"] if contents[room]["south"] != "n/a" else None
        east = contents[room]["east"] if contents[room]["east"] != "n/a" else None
        west = contents[room]["west"] if contents[room]["west"] != "n/a" else None
        createdRoom = Room(room, description, north, south, east, west)
        for object in contents[room]["objects"]:
            objID = object["objID"]
            objType = object["type"]
            objDesc = object["description"]
            if objType == "door":
                createdObj = Door(objID, room, contents[room][object["direction"]])
                createdRoom.doors.append(createdObj)
            elif objType != "boss" and objType != "enemy":
                createdObj = Object(objID, objType, objDesc)
                if objType == "weapon":
                    createdObj.setDmg(object["damage"])
                if objType == "healing":
                    createdObj.setHealing(object["healing"])
                createdRoom.addObject(createdObj)
            else:
                objHealth = object["health"]
                objDamage = object["damage"]
                createdObj = Enemy(objID, objHealth, objDamage, objDesc)
                createdRoom.addEnemy(createdObj)
            for interaction in object["interactions"]:
                createdObj.addInteraction(interaction)
        gameRooms.append(createdRoom)
    return gameRooms

# parseUserInput method that uses regex to naturally process userInput and progress through the game
def parseUserInput(userInput, player, currentRoom):
    # regex patterns based on defined verbs
    go = re.compile(r"^GO")
    take = re.compile(r"^TAKE")
    op = re.compile(r"^OPEN")
    use = re.compile(r"^USE")
    look = re.compile(r"^LOOK")
    fight = re.compile(r"^FIGHT")
    using = re.compile(r"^USING")
    rules = re.compile(r"^RULES")
    bag = re.compile(r"^BAG")
    direction = re.compile(r"^(NORTH|SOUTH|EAST|WEST)")
    
    # splits the userInput into separate words (limiter is a space)
    modifiedInput = userInput.split()
    
    # handles printing player's inventory
    if re.search(bag, modifiedInput[0]):
        player.getInventory()
    
    # handles printing the instructions again
    elif re.search(rules, modifiedInput[0]):
        printInstructions()
    
    # handles the LOOK verb and returning the object's description
    elif re.search(look, modifiedInput[0]):
        # if item is not specified, returns the description of the room
        if(len(modifiedInput) == 1):
            currentRoom.printDescription()
        else:
            obj = modifiedInput[1]
            result = currentRoom.printObjectDescription(obj)
            if result == -1:
                print("You did not input an object in the room")
    
    # handles the OPEN verb and allows doors to be opened
    elif re.search(op, modifiedInput[0]):
        # if item is not specified, returns out of function
        if(len(modifiedInput) == 1):
            print("Object to open not specified.")
            return
        obj = modifiedInput[1]
        result = currentRoom.getDoor(obj)
        if result == -1:
            print("You did not input a valid door to open!")
        else:
            result.isOpen = True
            print("Door has been opened!")
            
    # handles the TAKE verb and transfers items from room to player's inventory
    elif re.search(take, modifiedInput[0]):
        # if item is not specified, returns out of function
        if(len(modifiedInput) == 1):
            print("Object to take not specified.")
            return
        obj = modifiedInput[1]
        result = currentRoom.getObject(obj)
        if result == -1:
            print("You did not input an openable object in the room")
            return 
        # allows items to transfer from the room and into the player's inventory
        elif "TAKE" in result.interactions:
            player.inventory.append(result)
            currentRoom.removeObject(obj)
            print("Successfully took " + str(result))
        else:
            print("You can't touch that and take it!")
            
    # handles the GO verb and allows player to move between rooms
    elif re.search(go, modifiedInput[0]):
        # if direction is not specified, return out of function
        if(len(modifiedInput) == 1):
            print("You need to specify where to go!")
            return
        # uses regex to parse the next direction
        if re.search(direction, modifiedInput[1]):
            #s switch case which changes the player's location based on if the door is open
            match modifiedInput[1]:
                case "NORTH":
                    if currentRoom.north != None:
                        if currentRoom.getDoor("DOORNORTH").isOpen:
                            player.currentRoom = currentRoom.north
                        else:
                            print("You need to open or unlock the door")
                case "SOUTH":
                    if currentRoom.south != None:
                        if currentRoom.getDoor("DOORSOUTH").isOpen:
                            player.currentRoom = currentRoom.south
                        else:
                            print("You need to open or unlock the door")
                case "EAST":
                    if currentRoom.east != None:
                        if currentRoom.getDoor("DOOREAST").isOpen:
                            player.currentRoom = currentRoom.east
                        else:
                            print("You need to open or unlock the door")
                case "WEST":
                    if currentRoom.west != None:
                        if currentRoom.getDoor("DOORWEST").isOpen:
                            player.currentRoom = currentRoom.west
                        else:
                            print("You need to open or unlock the door")
        
    # handles FIGHT verb to allow for interaction between player and NPC
    elif re.search(fight, modifiedInput[0]):
        # no enemies able to be fought
        if len(currentRoom.enemies) == 0:
            print("There's nothing for you to fight")
        # no enemy provided
        elif (len(modifiedInput) == 1):
            print("You need to specify who you want to fight!")
        else: 
            enemyToFight = currentRoom.getEnemy(modifiedInput[1])
            if enemyToFight == -1:
                print("There is no such enemy in the room!")
                pass
            # checks the values the object to do damage with
            # otherwise, do default damage with UNARMED weapon
            if len(modifiedInput) > 2 and re.search(using, modifiedInput[2]):
                obj = player.getItem(modifiedInput[3])
                if obj == -1:
                    print("You do not have the specified item!")
                    return
                print("Starting Fight!\n")
                enemyToFight.health -= obj.damage
                player.health -= enemyToFight.damage
            else:
                print("Starting Fight but you're unarmed!\n")
                enemyToFight.health -= 1
                player.health -= enemyToFight.damage
            
            # if enemy is killed, remove from the room
            if enemyToFight.health <= 0:
                print("You have slain the enemy!")
                currentRoom.enemies.remove(enemyToFight)
            else:
                print(enemyToFight)              
            
            # update user on their current state
            print("You have " + str(player.health) + " left!")
                    
    # handles the USE verb for interactions with player inventory
    elif re.search(use, modifiedInput[0]):
        # if item not provided, return
        if len(modifiedInput) == 1:
            print("You did not input the item you wanted to use!")
            return
        item = player.getItem(modifiedInput[1])
        if item == -1:
            print("You don't have that item in your inventory!")
        else:
            # handles different interaction based on item type
            if item.type == "healing":
                if item.healing >= 0: 
                    print("You gained: " + str(item.healing) + " health")
                else:
                    print("Uh oh, side effect! You lost: " + str(item.healing) + " health")
                player.health += item.healing
                print("You have " + str(player.health) + " left!")
            elif item.type == "weapon":
                print("Here's your weapon: " + str(item))
            # if USE not in items vocab, return default message
            else:
                print("You cannot use this item.")
        

# prints rules on how to play the game
def printInstructions():
    print("\n\nHere are the instructions to play the game! Please use the following verbs for the intended function")
    print("\"GO\" followed by a cardinal direction (north, south, etc.) will allow you to travel to another room")
    print("note: doors must be unlocked for you to travel to a specific room")
    print("\"TAKE\" will take a specified object from the current room you are in and store it in your inventory")
    print("\"OPEN\" will allow you to open doors throughout the vault, allowing you to traverse through the dungeon")
    print("\"USE\" will allow you use items in your inventory on different objects within the room")
    print("\"LOOK\" will allow you look and observe different items in the room")
    print("\"FIGHT\" will allow you to attack enemies \"USING\" a weapon in your inventory")
    print("\"BAG\" will print all the items you have in your inventory")
    print("If you need to look over these rules again, please type \"RULES\"")

# main game loop, which exits if player wins the game, or dies
def playGame(player, gameRooms):
    while player.currentRoom != "winRoom" and player.health > 0:
        currentRoom = ""
        print("\n\nYou are currently in: " + player.getCurrentRoom())
        print("Here are the objects you can interact with: ")
        for room in gameRooms:
            if room.name == player.getCurrentRoom():
                room.printAllObjects()
                currentRoom = room
        userInput = input("What is your action?: ").upper()
        parseUserInput(userInput, player, currentRoom)

# main function that runs the entire game and handles system output
def main():
    if len(sys.argv) != 2:
        print("Error Detected, Game File Not Passed In, Exiting Program")
        return
    print("Welcome to the a Fallout Inspired Dungeon! Explore an abandoned fallout shelter and seek to find new treasure & weapons!")
    print("Explore the dungeon and the exit to win the game! Interact with different objects and rooms to expand your inventory!")
    print("You will start off with 40 HP and you will need to fight your way to survive! Health items are found in rooms, and some can have negative effects")
    printInstructions()
    fileName = sys.argv[1]
    gameRooms = parseGameFile(fileName)
    player = Player("Lobby")
    playGame(player, gameRooms)
    if player.currentRoom == "winRoom": 
        print("Congratulations! You have escaped Vault 77! Come play again!")
    else:
        print("You Died.... Try again and explore the unknown in Vault 77!")

if __name__ == "__main__":
    main()
