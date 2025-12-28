
def read_in_file():
    file = ""

    try:
        file = open("Task_4_File.txt","r")

    except FileNotFoundError:
        print("The file was not found. Please check the file path and try again.")
        return

    set_of_words = set(file.read().split(' '))
    print(set_of_words)
    file.close()

    return

read_in_file()