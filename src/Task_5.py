#method 1: add items
#method 2: sell items
#method 3: display items

stock_dictionary = {
    "banana":20,
    "newspapers":16,
    "loaves":4,
    "milk":34
}

def add_item(item, quantity):

    if quantity == 0:
        print(f"ERROR: cannot add '0' of {item}")
        return

    if item in stock_dictionary:
        stock_dictionary[item] += quantity
        print(f"{item} has been updated with a new quantity of: {quantity}")
        return
    else:
        stock_dictionary[item] = quantity
        print(f"{item} has been added with a quantity of: {quantity}")
        return

def sell_items(item,quantity):

    if item not in stock_dictionary:
        print("ERROR: trying to sell an item that doesn't exist in the stock")
        return

    if quantity == 0:
        print(f"ERROR: cannot sell '0' of {item}")
        return

    if stock_dictionary[item] < quantity:
        print("ERROR: quantity being sold doesn't currently exist in the stock")
        return

    stock_dictionary[item] -= quantity

    if stock_dictionary[item] == 0:
        del stock_dictionary[item]

    return f"{quantity} of {item} has been sold"

def display_items():

    if stock_dictionary.items() == 0:
        print("ERROR: no items in stock")
        return

    for key, value in stock_dictionary.items():
        print(f"{key}: {value}")

def main():
    display_items()

main()