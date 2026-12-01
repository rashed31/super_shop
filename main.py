from add_product import add_product
from update_product import update_product
from delete_product import delete_product
from display_product import display_product
from show_category import show_category
from generate_report import generate_report  
from search_product import search_product       



# MAIN FUNCTION: Menu-driven program
def main():
    while True:
        print("\n" + "=" * 35)
        print("   Product MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add Product")
        print("2. Search Product")
        print("3. Update price")
        print("4. Delete Product")
        print("5. Display All Products")
        print("6. Show Category")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            search_product()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            display_product()
        elif choice == "6":
            show_category()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()