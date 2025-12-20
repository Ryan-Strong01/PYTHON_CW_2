#read in optometry file
#gets average age of group
#gets percentage of each group

def read_in_file():

    provided_records = []
    file = ""
    try:
        file = open("optometry.txt", "r")
    except:
        print("ERROR: A file with that name could not be found")
        file.close()
        return

    for every_line in file:
        every_line = every_line.strip()

        if every_line.startswith("#") or every_line == "":
            continue

        provided_records.append(every_line)
    file.close()

    if len(provided_records) == 0:
        print("ERROR: No optometry records currently exist")
        return

    return provided_records

def get_average_age(records):#dictionary consisting of eye colour and a 2 value list - value 1 is the sum age, 2 is the total count of the group
    colour_dictionary = {}#key will be colour, value will be the list

    if len(records) == 0:
        print("ERROR: no values found in list passed through")
        return

    for each_record in records:
        split_record = each_record.strip().split(",")

        eye_colour = split_record[0].strip()
        age = split_record[1].strip()

        if eye_colour in colour_dictionary: #if eye colour already present, add to it
            colour_dictionary[eye_colour][0] += int(age)#increment the sum age
            colour_dictionary[eye_colour][1] += 1#increment the total count
        else:
            colour_dictionary[eye_colour] = [int(age), 1]

    for key, value in colour_dictionary.items():
        print(f'the average age for eye colour {key} is: {value[0]/value[1]:.1f}')

def get_percentage_for_each_group(records):
    colour_dictionary = {}
    if len(records) == 0:
        print("ERROR: no values found in list passed through")
        return

    total_sum = 0
    for each_record in records:
        total_sum += 1
        split_record = each_record.strip().split(",")
        eye_colour = split_record[0].strip()

        if eye_colour in colour_dictionary:
            colour_dictionary[eye_colour] += 1
        else:
            colour_dictionary[eye_colour] = 1

    for key, value in colour_dictionary.items():
        print(f'the percentage of people with {key} colour eyes is: {value/total_sum*100:.1f}%')




def main():
    get_average_age(read_in_file())
    get_percentage_for_each_group(read_in_file())

main()