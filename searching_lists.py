#to search through a list in python we can use the in operator like in our for in loop
#but instead of looping or using a for, we check to see if a value is in the list
names = ["Zach","Tim","Courtney"]

#we ask the user to see if there is someone in the list
find_name = input("Give me a name you wish to find ")

#the in keyword will return a true or a false
if find_name in names:
    print("Found", find_name)
    
    #when searching for a value, if you find it you also can find its index aka where the item is located
    #if you want to see what index something is in, you can use the index() function ad put the serach term in the parenthesis
    found_name_index = names.index(find_name)
    print(found_name_index)

    #then i could modify the values if i wanted to because I know the index of the item i found
    names[found_name_index] = input("What do you want to change the name to? ")
    

else:
    print(find_name, "not found")

print(names)