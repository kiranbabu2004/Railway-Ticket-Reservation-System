trains = {
    101: ["Express A", 50, 120],
    102: ["Express B", 40, 150],
    103: ["Superfast C", 60, 200]
}

bookings = []

def display_trains():
    print("\nAvailable Trains:")
    print("Train No | Train Name     | Seats | Fare")
    for t_no, details in trains.items():
        print(f"{t_no:<8} | {details[0]:<14} | {details[1]:<5} | {details[2]}")

def book_ticket():
    display_trains()
    try:
        train_no = int(input("\nEnter Train Number to book: "))
        if train_no in trains:
            name = input("Enter Passenger Name: ")
            seats = int(input("Enter number of seats: "))
            if seats <= trains[train_no][1]:
                cost = seats * trains[train_no][2]
                trains[train_no][1] -= seats
                bookings.append([name, train_no, seats, cost])
                print(f"Booking Successful! Total Fare: ₹{cost}")
            else:
                print("Not enough seats available.")
        else:
            print("Invalid Train Number.")
    except ValueError:
        print("Please enter valid input.")

def view_bookings():
    if bookings:
        print("\nCurrent Bookings:")
        print("Name         | Train No | Seats | Fare")
        for b in bookings:
            print(f"{b[0]:<12} | {b[1]:<8} | {b[2]:<5} | ₹{b[3]}")
    else:
        print("No bookings yet.")

def cancel_ticket():
    name = input("Enter passenger name to cancel ticket: ")
    found = False
    for b in bookings:
        if b[0] == name:
            trains[b[1]][1] += b[2]
            bookings.remove(b)
            print("Ticket cancelled successfully.")
            found = True
            break
    if not found:
        print("No booking found for this passenger.")

while True:
    print("\n===== Railway Ticket Reservation System =====")
    print("1. View Trains")
    print("2. Book Ticket")
    print("3. View Bookings")
    print("4. Cancel Ticket")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_trains()
    elif choice == "2":
        book_ticket()
    elif choice == "3":
        view_bookings()
    elif choice == "4":
        cancel_ticket()
    elif choice == "5":
        print("Thank you for using the Railway Reservation System!")
        break
    else:
        print("Invalid choice! Please try again.")
