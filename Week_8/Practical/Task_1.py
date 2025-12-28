def retrieve_rainfall_list():
    print("Please enter the rainfall for the months January to December.")

    rainfall_dict = {
        "January": 0.0,
        "February": 0.0,
        "March": 0.0,
        "April": 0.0,
        "May": 0.0,
        "June": 0.0,
        "July": 0.0,
        "August": 0.0,
        "September": 0.0,
        "October": 0.0,
        "November": 0.0,
        "December": 0.0
    }

    for each_month in rainfall_dict:
        no_valid_input_provided = True
        while no_valid_input_provided:
            rainfall = input(f"Please enter the rainfall for {each_month}: ")

            try:
                rainfall = float(rainfall)

                if rainfall < 0:
                    print("rainfall cannot be negative. Please enter a valid value.")
                    continue
            except:
                print("Invalid input. Please enter a numeric value.")
                continue

            rainfall_dict[each_month] = rainfall
            no_valid_input_provided = False

    return list(rainfall_dict.values())

def return_sum_rainfall(rainfall):
     print(sum(rainfall))

list = retrieve_rainfall_list()
return_sum_rainfall(list)