#Task 1 Part A - enter a number and return all numbers up to that number
def return_the_sum_of_all_numbers_up_to_and_including_a_given_number():
    valid_number_provided = False
    valid_number = 0
    while not valid_number_provided:#while loops continue as long as the specified condition is true
        number = input("Please enter an even whole number: ")

        try:
            number = int(number)

            if number % 2 != 0:
                print("The number provided is not valid - please try again")
                continue

            if number <= 0:
                print("The number provided is not valid - please try again")
                continue

            valid_number = number
            valid_number_provided = True
        except:
            print("The number provided is not valid - please try again")

    running_total = 0
    for i in range(valid_number + 1):#go up to number + 1 so it includes the number entered
        if i % 2 == 0:#for loops range goes (start,stop,increment) - if if only 1 provided it is (stop)
            running_total += i

    print(f'The sum of all numbers up to {valid_number} is {running_total}')

#Task 1 Part B - gets all the numbers, then checks it's divisible by 3 and if it is averages the total of them
def calculate_average_of_numbers_divisible_by_3():
    numbers = []

    for i in range (1, 6):
        valid_number_provided = False
        while not valid_number_provided:
            number = input(f'Please enter number {i}: ')

            try:
                validate_type = float(number)
            except:
                print(f'valid number not provided for number {i} - try again')
                continue

            if float(number) <= 0:
                print(f'valid number not provided for number {i} - try again')
                continue

            numbers.append(float(number))
            valid_number_provided = True

    running_count = 0
    running_total = 0
    for i in numbers:
        if i % 3 == 0:
            running_count += 1
            running_total += i

    if running_count == 0:
        print('No numbers divisible by 3 were provided')
        return

    average = running_total/running_count
    print(f'the average of all provided numbers divisible by 3 is {average:.2f}')
    return

def main():
    calculate_average_of_numbers_divisible_by_3()

main()
