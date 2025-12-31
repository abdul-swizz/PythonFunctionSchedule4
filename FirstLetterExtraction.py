#This line of code extract the first letter from name, Can be used to create an avatar ot initial

# noinspection SpellCheckingInspection
# This comment only suppress warnings
name = ['Abdul', 'Sadiq', 'john', 'Micheal', 'rabiu']
extract = list(map(lambda n: n.capitalize()[0:2], name))
index = 0
#The for loop, Picks the first alphabet and assign it to each name from the list name
for i in extract:
    # noinspection PyRedeclaration,PyTypeHints
    i = name[index]
    print(extract[index],i.capitalize())
    index += 1


