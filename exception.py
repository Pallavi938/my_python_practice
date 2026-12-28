try:
    with open("sales.txt", "r") as file:
        data = file.readlines()

    sales = []
    for value in data:
        sales.append(int(value.strip()))
 
    if sales:
        total_sales = sum(sales)
    average_sales = total_sales / len(sales)

    print("Total Sales:", total_sales)
    print("Average Sales:", average_sales)
    else:
        print("No sales data found.")


except FileNotFoundError:
    print("File not found.")
except ValueError as e:
    print("An error occurred:", e)