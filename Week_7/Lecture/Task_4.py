import matplotlib.pyplot as plt
import numpy as np

def read_in():
    the_countries_file = open("biggest_countries.txt","r")
    countries = []

    for each_country in the_countries_file:
        each_country = each_country.strip("\n")

        if each_country.startswith("#"):
            continue

        country_name, area = each_country.split(",")
        country_name = country_name.strip()
        area = area.strip()

        country_info = [country_name, area]
        countries.append(country_info)

    return countries

def plot_countries():
    countries = read_in()
    country_names = [x[0] for x in countries]
    areas = [int(x[1]) for x in countries]

    plt.pie(areas, labels=country_names)
    plt.show()

plot_countries()