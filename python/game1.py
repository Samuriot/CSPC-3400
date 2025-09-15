# Jomikael Ruiz
# CPSC 3400
# game1.py

import sys

# node class for BST
class Node:
    def __init__(self, nodeId, type, response, parentId=None, leftId=None, rightId=None):
        self.left = None
        self.right = None
        self.nodeId = nodeId
        self.type = type
        self.response = response
        self.parentId = parentId
        self.leftId = leftId
        self.rightId = rightId

# main playGame() function that runs the 20 questions simulation
# playGame() is a recursive function that runs on a modified insertion algorithm 
# for BSTs, that allows the game to insert new questions/answers as the player continues
def playGame(node, counter, childID = None):
    # base cases
    # 20 question limit counter
    if counter >= 20:
        print("I've run out of questions, You Win!")
        return node
        
    # if you end up on an empty leaf node that should be an answer
    if node == None:
        print("I've run out of things to guess! Help me learn how to beat you next time.")
        newObject = input("Provide a new thing to add to my knowledge: ")
        print("Thanks! I will place " + newObject + " where it belongs based on what you've told me")
        return Node(childID, "answer", newObject)
    
    # recursive step
    else:
        counter += 1
        # if tree for questions
        if node.type == "question":
            response = node.response
            userInput = input(response + " (y/n): ")
            userInput = userInput.lower()
            # traverse left side of tree if answer is correct, traverse right otherwise
            if userInput == "y":
                node.left = playGame(node.left, counter, (2 * int(node.nodeId) + 1))
            else:
                node.right = playGame(node.right, counter, (2 * int(node.nodeId) + 2))
        
        # if tree for answer/leaf nodes
        if node.type == "answer":
            userInput = input("Is it a(n) " + node.response + "? (y/n): ")
            userInput = userInput.lower()
            # if answer is correct, return the current node
            if userInput == "y":
                print("I win! Better luck next time.")
            # if answer is incorrect, ask for a new question, create new node, & insert into tree
            else:
                print("I really thought it was going to be a(n) " + node.response  + "!")
                print("Give me a new yes/no question relevant to a(n) " + node.response)
                inputQuestion = input("Provide new question: ")
                inputResponse = input("Would a(n) " + node.response + 
                                      " be associated with a yes or no answer to your new question? (y/n): ")
                newQuestionNode = Node(childID, "question", inputQuestion, node.parentId)
                node.parentId = childID
                inputResponse = inputResponse.lower()
                # makes sure nodes are placed in the right path
                if inputResponse == "y":
                    newQuestionNode.left = node
                else:
                    newQuestionNode.right = node
                # return the newly created node to reorganize the tree
                return newQuestionNode
        return node
        
# assumes fileName is a valid file path with organization based on provided tree files
# readFile() will return the root of the entire BST
def readFile(fileName):
    # handles file Input/Output & stores data in array
    file = open(fileName)
    nodeTree = file.readlines()
    numNodes = len(nodeTree)
    if numNodes == 0:
        return None
    nodeList = []
    
    print("Thanks for passing me my database!")
    # reads data from file and creates a Node structure
    for i in range(numNodes):
        # removed colons from files reading and \n from last index
        node = nodeTree[i].split(':')
        node[-1] = node[5].strip("\n")
        node = Node(node[0], node[1], node[2], node[3], node[-2], node[-1])
        nodeList.insert(int(node.nodeId), node)
        
    # sorts the array for more efficient array index calling, rather than searching the list
    nodeList.sort(key = lambda x: int(x.nodeId))
        
    # build bst from sorted array
    for i in range(numNodes):
        currentNode = nodeList[i]
        # checks if there is a left child, converts it to int & connects path
        if currentNode.leftId != "":
            leftIndex = int(currentNode.leftId)
            if (leftIndex < numNodes):
                currentNode.left = nodeList[leftIndex]
                
        # checks if there is a right child, converts it to int & connects path
        if currentNode.rightId != "":
            rightIndex = int(currentNode.rightId)
            # bounds checking to prevent OutOfBounds exception
            if (currentNode.rightId != "" and rightIndex < numNodes):
                currentNode.right = nodeList[rightIndex]
    
    # return the root instead of the whole list
    return nodeList[0]
        
# main function that handles checking for command line arguments & main game loop
if __name__ == "__main__":
    # reads in a database from a command line argument
    root = None
    if len(sys.argv) == 2:
        fileName = sys.argv[1]
        root = readFile(fileName)
    response = "y"
    print("Starting the 20 questions game.")
    # if nothing is returned from file read, no file was passed in
    if root == None:
        print("No database passed in.")
        userInputedQ = input("Provide the first question: ")
        root = Node(0, "question", userInputedQ)
    
    # game loop that ensures game still runs
    while response == "y":
        counter = 0
        playGame(root, counter)
        response = input("Would you like to play again? (y/n): ")
        response = response.lower()
