def main():
    prod_nums = ['V475', 'F987', 'Q143', 'R688']

    user_request = input("Enter a product number: ")

    if user_request in prod_nums:
        print("product found")
    else:
        print("product not found")

main()