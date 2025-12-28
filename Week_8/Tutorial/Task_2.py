#1. dictionary declaration
#2. get students
#3. print len of dictionary
#4. loop through and list each key-value pair

#1
students = {}

#2
def main():
    for i in range(4):
        print(f"Please enter the details for student {i+1}: ")
        name = input("Name: ")
        if len(name) == 0:
            print("Name cannot be empty. Please enter a valid name.")
            name = input("Name: ")

        age = input("Age: ")
        if not age.isdigit() or int(age) <= 0:
            print("Age must be a positive integer. Please enter a valid age.")
            age = input("Age: ")

        students[name] = int(age)

    #3
    print(f"You have entered the details for {len(students)} students")

    #4
    print("Here are the details of those students:")

    for key,value in students.items():
        print(f"Name: {key}, Age: {value}")

main()