# working with lists
from pyscript import display


sections = ['Emerald', 'Ruby', 'Sapphire', 'Topaz']
display(f'10-{sections[1]}', target= 'output')

fav_color = 'black'
display(list(fav_color), target='output') # converting data into a list

batch1 = ['Galang', 'Cabatingan', 'Gonzales']
batch2 = ['Nardo', 'Villegas']
officers = batch1 + batch2 # combining strings
display(officers, target='output')

huntrix = ['rumi', 'mira', 'zoey']
huntrix.append('jungkook') # adding an element
display(huntrix, target='output')

saja_boys = ['jinu', 'abby', 'baby', 'mystery', 'romance']
saja_boys.insert(1, 'koby') # inserting an element 
display(saja_boys, target ='output')

smartphones = ['samsung','apple','redmi','nokia']
del smartphones[3] # deleting an elemnt
smartphones.remove('redmi') # removing an element
smartphones.pop(0)
smartphones.clear() # clears]ing a list
display(smartphones, target='output')

laptops = ['lenovo','apple','acer','hp','asus',"msi",'dell','dell']
display('msi' in laptops, target='output')
display(len(laptops), target='output') # counts the number of elements
display(laptops.count('dell'), target='output') 

dup_laptops = laptops.copy() # duplicates a list
display(dup_laptops, target='output') 

games = ['genshin impact', 'assassin\'s creed','modern warfare','bugsnax','red dead redemption'] 
games.sort() # sorts the items/elements
games.reverse() # reverses the order of elements
display(games, target='output')

numbers = [3, 2, 4, 1, 5, 6, 7]
display(sorted(numbers), target='output')
display(numbers, target='output')