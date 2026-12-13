## Keeps all of the characters and saves their likes and dislikes 
##All character names 
default quest = Manager()
define mystery = Character("???")
define toby = Character("Toby")
define you = Character("You")
define ben = Character("Benjy")
define interviewer = Character("Interviewer")
define ed = Character("Eddie")

default benjyStats = CharacterStats("Benjy", ["Blueberries"], 0, ["Fruity", "Sweet"])
default tobyStats = CharacterStats("Toby", ["none"], 25, ["Bitter", "Sweet"])
default edStats = CharacterStats("Eddie", ["Beer"], 10, ["Strong"])

###Gift Basic 
## Check Gift Tags, especially for drinks. 

init python:
    class CharacterStats():
        def __init__(self, name, giftlist, affection, likedTags):
            ##Must remember name of character, gift list, and affection. 
            self.name = name
            # ~A cute description to describe this item, hehe~
            self.giftlist = []
            self.affection = affection 
            self.likedTags = []
    class IncreaseDecreaseStats():
        def __init__(CharacterStats, Item): 
            self.CharacterStats = CS
            self.Item = I
        def checkItemorTags(CS, I): 
            if I.category == "item": 
                checkItem(CS.giftlist, I.name)
            elif I.category == "drink": 
                checkTags(CS.likedTags, I.tags)
            else: 
                pass 
        def checkItem(giftlist, name): 
            for g in giftlist: 
                if g == I.name: 
                    return True 
            return False 
        def checkTags(likedTags, tags): 
            multi = 0 
            for T in likedTags: 
                for t in tags: 
                    if T == t: 
                        multi +=1 
            return multi 


### Benjy Corruption 

default benjyCorruption = 0 

        
