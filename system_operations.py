import csv
from multiprocessing import Value
from unittest import expectedFailure

def add_product():

    try:
      name = input("Enter Name: ")
      price = float(input("Enter Price: "))
      quantity = int(input("Enter Quantity: "))

      with open('data.csv', 'a', newline='') as file:

          fields = ["name", "price", "quantity"]

          writer = csv.DictWriter(file, fieldnames=fields)

          writer.writerow({
              "name": name,
              "price": price,
              "quantity": quantity,
          })
      print("Succesfully added product!")
      print("")

    except ValueError as e:

      print(f"Error: {e}")

def get_all_products():
    with open('data.csv', 'r') as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            print(row)
    print("")

def update_product():

    rows = []

    search_name = input("Enter product name to update: ")
    with open("data.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["name"] == search_name:
                row["price"] = float(input("Enter new price: "))
                row["quantity"] = int(input("Enter new quantity: "))

            rows.append(row)

    with open("data.csv", "w", newline="") as file:

        fields = ["name", "price", "quantity"]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        writer.writerows(rows)

    print("Product updated!")
    print("")

def delete_product():
    rows = []

    delete_product = input("Enter product to delete: ")

    with open("data.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["name"] != delete_product:
                rows.append(row)

    with open("data.csv", "w", newline="") as file:

        fields = ["name", "price", "quantity"]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        writer.writerows(rows)

    print("Product deleted!")
    print("")