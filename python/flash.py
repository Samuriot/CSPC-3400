# Jomikael Ruiz
# CPSC 3400 Participation
# 2/5/25

import random

# Node structure to store flashcards
class Flashcard:
    def __init__(self, answer, definition):
        self.answer = answer
        self.definition = definition

    def __str__(self):
        return "{0}\nAnswer: {1}".format(self.definition, self.answer)

if __name__ == "__main__":
    # reads content from flashcards.txt & prints out the order + appends to a list
    file = open("flashcards.txt")
    flashcards = file.readlines()
    numTests = len(flashcards)
    cardList = []
    print("\nOld Order")
    # prints the contents of flashcards.txt
    for i in range(numTests):
        card = flashcards[i].split(':')
        card = Flashcard(card[0], card[-1].strip())
        print(card)
        print()
        cardList.append(card)

    # shuffle contents of list, then print out contents for user to answer
    # what changed: changed from linked list to regular list
    random.shuffle(cardList)
    print("\nNew Order")
    for i in range(numTests):
        print(cardList[i].definition)
        userin = input("Answer: ")
        if userin == cardList[i].answer:
            print("Correct! Getting next card.")
        else:
            print("Incorrect. Consider dropping out.")
