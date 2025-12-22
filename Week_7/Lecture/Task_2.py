
def sales():
    sales = [0, 0, 0, 0, 0]
    print("Enter the sales for each day")

    for i in range(len(sales)):
        num_of_sales = float(input(f"Please enter the number of sales for day {i + 1}: "))
        sales[i] = num_of_sales

    print("Here are the sales for the week:")
    for x in range(len(sales)):
        print(f"£{sales[x]:.2f}")

def employees():
    employees = [0,0,0,0,0,0]
    hourly_pay = [0,0,0,0,0,0]

    for i in range(len(employees)):
        hours = float(input(f"Please enter the hours worked for employee {i + 1}: "))
        employees[i] = hours

    for y in range(len(hourly_pay)):
        pay = float(input(f"Please enter the hourly pay for employee {y + 1}: "))
        hourly_pay[y] = pay

    for u in range(len(employees)):
        pay = employees[u] * hourly_pay[u]
        print(f"the pay for employee {u + 1} is £{pay:.2f}")

def main():
    employees()

main()