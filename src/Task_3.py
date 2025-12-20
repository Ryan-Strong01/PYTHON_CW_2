#evaluate the efficiency of 2 given algorithms
from operator import truediv


def time_taken_using_A1_algorithm(n):

    try:
        n = int(n)
    except:
        print("ERROR: number 'n' provided is not the correct type")
        return

    if n == 0:
        print("ERROR: number 'n' provided cannot be zero")
        return

    cubed = int(n)**3
    multiplier = 0.0045
    time_taken = multiplier * cubed
    return time_taken

def time_taken_using_A2_algorithm(n):

    try:
        n = int(n)
    except:
        print("ERROR: number 'n' provided is not the correct type")
        return

    if n == 0:
        print("ERROR: number 'n' provided cannot be zero")
        return

    squared = int(n)**2
    first_number = 0.36
    first_multiplied = first_number * squared

    second_number = 0.15
    second_multiplied = second_number * n

    time_taken = first_multiplied + second_multiplied
    return time_taken

def main():
    n = 0
    A1_is_more_time_efficient = True

    while A1_is_more_time_efficient:
        n += 1

        if time_taken_using_A1_algorithm(n) > time_taken_using_A2_algorithm(n):
            print(f"At value '{n}' for n, the algorithm becomes more time efficient")
            A1_is_more_time_efficient = False
            break

main()

