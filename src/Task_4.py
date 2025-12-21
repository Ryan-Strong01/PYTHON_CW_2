def find_max(the_list):

    if len(the_list) == 0:
        return "ERROR: list provided is empty"#putting string in return rather than print otherwise it returns 'None' for provided return

    try:
        for every_number in the_list:
            number = float(every_number)
    except:
        return "ERROR: list contains invalid data types"

    max_value = float(the_list[0])

    for number in the_list:
        if float(number) > max_value:
            max_value = float(number)

    return f'the maximum value is: {max_value}'

def main():
    result = find_max([7, 2, 9, 4, 5])
    print(result)

main()