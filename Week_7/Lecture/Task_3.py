def read_in():
    the_actors_file = open("actors.txt","r")
    actors_list = []

    for every_line in the_actors_file:
        every_line = every_line.strip("\n")

        if every_line[0] == "#":
            continue
        ID, Forename, Surname, Mark, YearOfStudy = every_line.split(",")
        Forename = Forename.strip()
        Surname = Surname.strip()
        Mark = Mark.strip()
        YearOfStudy = YearOfStudy.strip()
        each_actor = [ID, Forename, Surname, Mark, YearOfStudy]
        actors_list.append(each_actor)
    the_actors_file.close()
    return actors_list

def print_summary():
    actors = read_in()
    for x in range(len(actors)):
        print(f"{actors[x][1] + " " + actors[x][2]} has got a score of {actors[x][3]}")

def get_average_score():
    actors = read_in()
    count = len(actors)
    sum = 0

    for each_actor in actors:
        sum += float(each_actor[3])

    average = round(sum/count, 2)
    return average

def get_minimum_score():
    actors = read_in()

    minimum_score = min(actors, key=lambda actor: float(actor[3]))
    print(minimum_score[3])

def retrieve_by_surname():
    actors = read_in()

    surname = input("Please enter a surname: ")

    for each_actor in actors:
        if surname in each_actor:
            print(each_actor)
            break

    print("entry not found")


retrieve_by_surname()