def search_fruit(fruits, item):

    if item in fruits:
        return fruits.index(item)

    else:
        return "Item not in list."

fruit_list = ["Apple", "Banana", "Orange", "Mango", "Grapes"]

fruit = input("Enter fruit to search: ")

print(search_fruit(fruit_list, fruit))