# ================================
# File: main.py
# Main Menu
# ================================
from rooms      import list_rooms, add_room
from screenings import list_screenings, add_screening
from movies     import list_movies, add_movie, update_movie, delete_movie
from customers  import list_customers, add_customer, update_customer
from tickets    import list_tickets, book_ticket, cancel_ticket
from reports    import report_all_screenings, report_occupancy, report_today

def movie_menu():
    while True:
        print("\n" + "="*40)
        print("        🎬 MOVIE MANAGEMENT")
        print("="*40)
        print("1. View movie list")
        print("2. Add new movie")
        print("3. Update movie")
        print("4. Delete movie")
        print("0. Back")
        print("="*40)

        choice = input("Select: ").strip()

        if choice == '1':
            list_movies()
        elif choice == '2':
            add_movie()
        elif choice == '3':
            update_movie()
        elif choice == '4':
            delete_movie()
        elif choice == '0':
            break
        else:
            print("⚠️ Please choose from 0-4!")

def customer_menu():
    while True:
        print("\n" + "="*40)
        print("      👤 CUSTOMER MANAGEMENT")
        print("="*40)
        print("1. View customer list")
        print("2. Add customer")
        print("3. Update customer")
        print("0. Back")
        print("="*40)

        choice = input("Select: ").strip()

        if choice == '1':
            list_customers()
        elif choice == '2':
            add_customer()
        elif choice == '3':
            update_customer()
        elif choice == '0':
            break
        else:
            print("⚠️ Please choose from 0-3!")

def ticket_menu():
    while True:
        print("\n" + "="*40)
        print("        🎟️ TICKET MANAGEMENT")
        print("="*40)
        print("1. View ticket list")
        print("2. Book new ticket")
        print("3. Cancel ticket")
        print("0. Back")
        print("="*40)

        choice = input("Select: ").strip()

        if choice == '1':
            list_tickets()
        elif choice == '2':
            book_ticket()
        elif choice == '3':
            cancel_ticket()
        elif choice == '0':
            break
        else:
            print("⚠️ Please choose from 0-3!")

def report_menu():
    while True:
        print("\n" + "="*40)
        print("            📊 REPORTS")
        print("="*40)
        print("1. All screenings")
        print("2. Seat occupancy rate")
        print("3. Today's screenings")
        print("0. Back")
        print("="*40)

        choice = input("Select: ").strip()

        if choice == '1':
            report_all_screenings()
        elif choice == '2':
            report_occupancy()
        elif choice == '3':
            report_today()
        elif choice == '0':
            break
        else:
            print("⚠️ Please choose from 0-3!")

def screening_menu():
    while True:
        print("\n" + "="*40)
        print("      📅 SCREENING MANAGEMENT")
        print("="*40)
        print("1. View screening list")
        print("2. Add screening")
        print("0. Back")
        print("="*40)

        choice = input("Select: ").strip()

        if choice == '1':
            list_screenings()
        elif choice == '2':
            add_screening()
        elif choice == '0':
            break
        else:
            print("⚠️ Please choose from 0-2!")

def main():
    while True:
        print("\n" + "="*40)
        print("     🎬 CINEMA MANAGEMENT SYSTEM")
        print("="*40)
        print("1. Movie Management")
        print("2. Customer Management")
        print("3. Ticket Management")
        print("4. Reports")
        print("5. Screening Management")
        print("0. Exit")
        print("="*40)

        choice = input("Select: ").strip()

        if choice == '1':
            movie_menu()
        elif choice == '2':
            customer_menu()
        elif choice == '3':
            ticket_menu()
        elif choice == '4':
            report_menu()
        elif choice == '5':
            screening_menu()
        elif choice == '0':
            print("\n👋 Goodbye!")
            break
        else:
            print("⚠️ Please choose from 0-5!")

if __name__ == "__main__":
    main()