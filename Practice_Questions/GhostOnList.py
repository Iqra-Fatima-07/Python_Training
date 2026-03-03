'''l = ["ghost", "bitch", "devil","zombie"]
if "ghost" in l:
    index = l("ghost")
    print("The Index of Ghost",index)
    l.remove("ghost")
    print(l)
else:
    print("Ghost Not found")'''
my_list = ["cat", "dog", "ghost", "lion", "tiger"]

if "ghost" in my_list:
    index = my_list.index("ghost")
    print("Ghost found at index:", index)

    my_list.remove("ghost")
    print("List after removing:", my_list)
else:
    print("Ghost not found in the list")