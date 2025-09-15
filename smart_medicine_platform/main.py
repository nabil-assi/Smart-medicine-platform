from proposal.proposal import ProjectProposal

def menu():
    print("\n=== Smart Medicine Donation Platform ===")
    print("1. Donate Medicine")
    print("2. Show Medicines")
    print("3. Show Statistics")
    print("4. Exit")

def main():
    project = ProjectProposal()
    while True:
        menu()
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Medicine name: ")
            category = input("Category: ")
            quantity = int(input("Quantity: "))
            expiry = input("Expiry (YYYY-MM-DD): ")
            project.add_medicine(name, category, quantity, expiry)
        elif choice == "2":
            project.list_medicines()
        elif choice == "3":
            project.show_statistics()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
