
##saves all drinks that found out. Can be sold at the bar. 
##default craftedDrinks = []
##default ingredientsToMix = []

##screen ingredientList(): 
## using inventory list 
    ##vbox: 
        ##align((0.5, 0.5))
        ##for i in playerManager.ingredientSystem; 
            ##var = ingredientSystem[i]
            ##textbutton "[var]" action ingredientsToMix.append(var)

##init python: 
    ##def Mix(ingredients): 
        ##for i in ingredients:

## return 


##label: 

    ##menu bargameMini: 
        ##"Add Ingredients": 
            ##if len(ingredientsToMix) <= 3:
                ##call screen ingredientList
            ##else: 
                ##"There's too many ingredients in there already!"
        ## "Mix": 
            ##$ Mix(ingredientsToMix)
            ##define ingredientList = []
        ## "Go Back": 
            ##jump Bar
        
# label mixdrinksdemo: 
#     menu: 
#         "Add Ice."       



