def show_menu():
    print("="*40)
    print("AI SMART CHARITY MANAGEMENT SYSTEM")
    print("="*40)
    print("1. Donor Management")
    print("2. Volunteer Management")
    print("3. Beneficiary Management")
    print("4. Event Management")
    print("5. Reports")
    print("0. Exit")
    print("="*40)

def main():
    while True:
        show_menu()

        choice = input("Select a menu: ")

        if choice == "1":
            print("\nDonor Management is under development.\n")
        elif choice == "2":
            print("\nVolunteer Management is under development.\n")
        elif choice == "3":
            print("\nBeneficiary Management is under development.\n")
        elif choice == "4":
            print("\nEvent Management is under development.\n")
        elif choice == "5":
            print("\nReports is under development.\n")
        elif choice == "0":
            print("\nThank you for using the system")
            break
        else:
            print("\nInvalid choice. Please try again.\n")

if __name__ == "__main__":
    main()