people = {
    "George":20,
    "Emma":25,
    "John":30,
    "Scott":12,
    "Billy": 34
}

def find_adult(name):
    if name in people:
        return True

    return False

def main():
    name = input("Please enter a name: ")
    if find_adult(name):
        print(f"{name} is present.")

main()