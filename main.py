import system_operations

def opening():
    print("")
    print("INVENTORY MANAGEMEMENT SYSTEM")
    print("")
    print("1. Add New Product")
    print("2. View All Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Exit")
    print("")

def main():
    
    opening()

    while True:
        option = int(input("Enter option: "))
        print("")

        if option == 1:
            system_operations.add_product()
        elif option == 2:
            system_operations.get_all_products()
        elif option == 3:
            system_operations.update_product()
        elif option == 4:
            system_operations.delete_product()
        elif option == 5:
            print("Thank you!")
            break

    print("")

main()