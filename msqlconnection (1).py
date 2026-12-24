import mysql.connector as con

# ---------------- DATABASE CONNECTION ----------------

db = con.connect(
    host="localhost",
    user="root",
    password="rose",
    database="theatre_management"
)

cursor = db.cursor()


# ---------------- ERROR HANDLING ----------------

def run_action(function):
    try:
        function()
    except ValueError:
        print("Invalid input! Please enter the correct type of value.")
    except con.Error as e:
        db.rollback()
        print("Database error:", e)


# ---------------- MOVIE ----------------

def add_movie():
    mid = int(input("Enter movie ID: "))
    name = input("Enter movie name: ")
    genre = input("Enter movie genre: ")
    lang = input("Enter movie language: ")
    rating = float(input("Enter movie rating: "))
    box = float(input("Enter total box office collection: "))

    query = """
    INSERT INTO movies
    (movie_id, movie_name, genre, language, rating, total_box_office)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (mid, name, genre, lang, rating, box))
    db.commit()
    print("Movie added successfully!")


def view_movie():
    cursor.execute("SELECT * FROM movies")
    records = cursor.fetchall()

    if not records:
        print("No movies found.")
    for record in records:
        print(record)


def update_movie():
    mid = int(input("Enter movie ID: "))
    box = float(input("Enter new box office collection: "))

    cursor.execute(
        "UPDATE movies SET total_box_office=%s WHERE movie_id=%s",
        (box, mid)
    )
    db.commit()

    if cursor.rowcount:
        print("Movie updated successfully!")
    else:
        print("Movie ID not found.")


def delete_movie():
    mid = int(input("Enter movie ID: "))

    cursor.execute("DELETE FROM movies WHERE movie_id=%s", (mid,))
    db.commit()

    if cursor.rowcount:
        print("Movie deleted successfully!")
    else:
        print("Movie ID not found.")


def menu_movie():
    while True:
        print("\n--- Movie Menu ---")
        print("1. Add")
        print("2. View")
        print("3. Update")
        print("4. Delete")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_action(add_movie)
        elif choice == "2":
            run_action(view_movie)
        elif choice == "3":
            run_action(update_movie)
        elif choice == "4":
            run_action(delete_movie)
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


# ---------------- SHOWS ----------------

def add_shows():
    sid = int(input("Enter show ID: "))
    mid = int(input("Enter movie ID: "))
    screen_id = int(input("Enter screen ID: "))
    show_date = input("Enter show date (YYYY-MM-DD): ")
    show_time = input("Enter show time (HH:MM:SS): ")
    price = float(input("Enter ticket price: "))

    if price < 0:
        print("Price cannot be negative.")
        return

    query = """
    INSERT INTO shows
    (show_id, movie_id, screen_id, show_date, show_time, ticket_price)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(
        query, (sid, mid, screen_id, show_date, show_time, price)
    )
    db.commit()
    print("Show added successfully!")


def view_shows():
    cursor.execute("SELECT * FROM shows")
    records = cursor.fetchall()

    if not records:
        print("No shows found.")
    for record in records:
        print(record)


def update_show():
    sid = int(input("Enter show ID: "))
    price = float(input("Enter new ticket price: "))

    if price < 0:
        print("Price cannot be negative.")
        return

    cursor.execute(
        "UPDATE shows SET ticket_price=%s WHERE show_id=%s",
        (price, sid)
    )
    db.commit()

    if cursor.rowcount:
        print("Show updated successfully!")
    else:
        print("Show ID not found.")


def delete_show():
    sid = int(input("Enter show ID: "))

    cursor.execute("DELETE FROM shows WHERE show_id=%s", (sid,))
    db.commit()

    if cursor.rowcount:
        print("Show deleted successfully!")
    else:
        print("Show ID not found.")


def menu_shows():
    while True:
        print("\n--- Shows Menu ---")
        print("1. Add")
        print("2. View")
        print("3. Update")
        print("4. Delete")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_action(add_shows)
        elif choice == "2":
            run_action(view_shows)
        elif choice == "3":
            run_action(update_show)
        elif choice == "4":
            run_action(delete_show)
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


# ---------------- CUSTOMERS ----------------

def customer_add():
    c_id = int(input("Enter customer ID: "))
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email ID: ")
    regis = input("Enter registration date (YYYY-MM-DD): ")

    query = """
    INSERT INTO customer
    (customer_id, customer_name, phone, email, registration_date)
    VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (c_id, name, phone, email, regis))
    db.commit()
    print("Customer added successfully!")


def customer_view():
    cursor.execute("SELECT * FROM customer")
    records = cursor.fetchall()

    if not records:
        print("No customers found.")
    for record in records:
        print(record)


def customer_update():
    c_id = int(input("Enter customer ID: "))
    name = input("Enter new customer name: ")
    phone = input("Enter new phone number: ")
    email = input("Enter new email ID: ")

    query = """
    UPDATE customer
    SET customer_name=%s, phone=%s, email=%s
    WHERE customer_id=%s
    """
    cursor.execute(query, (name, phone, email, c_id))
    db.commit()

    if cursor.rowcount:
        print("Customer updated successfully!")
    else:
        print("Customer ID not found.")


def customer_delete():
    c_id = int(input("Enter customer ID: "))

    cursor.execute(
        "DELETE FROM customer WHERE customer_id=%s", (c_id,)
    )
    db.commit()

    if cursor.rowcount:
        print("Customer deleted successfully!")
    else:
        print("Customer ID not found.")


def menu_customers():
    while True:
        print("\n--- Customer Menu ---")
        print("1. Add")
        print("2. View")
        print("3. Update")
        print("4. Delete")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_action(customer_add)
        elif choice == "2":
            run_action(customer_view)
        elif choice == "3":
            run_action(customer_update)
        elif choice == "4":
            run_action(customer_delete)
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


# ---------------- BOOKING ----------------

def do_booking():
    booking_id = int(input("Enter booking ID: "))
    c_id = int(input("Enter customer ID: "))
    sid = int(input("Enter show ID: "))
    no_ticket = int(input("Enter number of tickets: "))
    cost = float(input("Enter total price: "))
    booking_date = input("Enter booking date (YYYY-MM-DD): ")

    if no_ticket <= 0 or cost < 0:
        print("Invalid number of tickets or price.")
        return

    query = """
    INSERT INTO booking
    (booking_id, customer_id, show_id, no_of_tickets, total_cost, booking_date)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(
        query, (booking_id, c_id, sid, no_ticket, cost, booking_date)
    )
    db.commit()
    print("Booking added successfully!")


def view_booking():
    cursor.execute("SELECT * FROM booking")
    records = cursor.fetchall()

    if not records:
        print("No bookings found.")
    for record in records:
        print(record)


def update_booking():
    booking_id = int(input("Enter booking ID: "))
    no_ticket = int(input("Enter new number of tickets: "))
    cost = float(input("Enter new total price: "))

    if no_ticket <= 0 or cost < 0:
        print("Invalid number of tickets or price.")
        return

    query = """
    UPDATE booking
    SET no_of_tickets=%s, total_cost=%s
    WHERE booking_id=%s
    """
    cursor.execute(query, (no_ticket, cost, booking_id))
    db.commit()

    if cursor.rowcount:
        print("Booking updated successfully!")
    else:
        print("Booking ID not found.")


def cancel_booking():
    booking_id = int(input("Enter booking ID: "))

    cursor.execute(
        "DELETE FROM booking WHERE booking_id=%s", (booking_id,)
    )
    db.commit()

    if cursor.rowcount:
        print("Booking cancelled successfully!")
    else:
        print("Booking ID not found.")


def menu_booking():
    while True:
        print("\n--- Booking Menu ---")
        print("1. Add")
        print("2. View")
        print("3. Update")
        print("4. Cancel")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_action(do_booking)
        elif choice == "2":
            run_action(view_booking)
        elif choice == "3":
            run_action(update_booking)
        elif choice == "4":
            run_action(cancel_booking)
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


# ---------------- SCREENS ----------------

def add_screen():
    screen_id = int(input("Enter screen ID: "))
    screen_name = input("Enter screen name: ")
    total_seats = int(input("Enter total number of seats: "))

    if total_seats <= 0:
        print("Seats must be more than zero.")
        return

    query = """
    INSERT INTO screens (screen_id, screen_name, total_seats)
    VALUES (%s, %s, %s)
    """
    cursor.execute(query, (screen_id, screen_name, total_seats))
    db.commit()
    print("Screen added successfully!")


def view_screen():
    cursor.execute("SELECT * FROM screens")
    records = cursor.fetchall()

    if not records:
        print("No screens found.")
    for record in records:
        print(record)


def update_screen():
    screen_id = int(input("Enter screen ID: "))
    name = input("Enter new screen name: ")
    seats = int(input("Enter new total number of seats: "))

    if seats <= 0:
        print("Seats must be more than zero.")
        return

    query = """
    UPDATE screens
    SET screen_name=%s, total_seats=%s
    WHERE screen_id=%s
    """
    cursor.execute(query, (name, seats, screen_id))
    db.commit()

    if cursor.rowcount:
        print("Screen updated successfully!")
    else:
        print("Screen ID not found.")


def remove_screen():
    screen_id = int(input("Enter screen ID: "))

    cursor.execute(
        "DELETE FROM screens WHERE screen_id=%s", (screen_id,)
    )
    db.commit()

    if cursor.rowcount:
        print("Screen removed successfully!")
    else:
        print("Screen ID not found.")


def menu_screen():
    while True:
        print("\n--- Screen Menu ---")
        print("1. Add")
        print("2. View")
        print("3. Update")
        print("4. Remove")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_action(add_screen)
        elif choice == "2":
            run_action(view_screen)
        elif choice == "3":
            run_action(update_screen)
        elif choice == "4":
            run_action(remove_screen)
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


# ---------------- PAYMENT ----------------

def add_payment():
    pid = int(input("Enter payment ID: "))
    booking_id = int(input("Enter booking ID: "))
    method = input("Enter payment method: ")
    status = input("Enter payment status: ")
    pay_date = input("Enter payment date (YYYY-MM-DD): ")

    query = """
    INSERT INTO payment
    (payment_id, booking_id, payment_method, payment_status, payment_date)
    VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (pid, booking_id, method, status, pay_date))
    db.commit()
    print("Payment added successfully!")


def view_payment():
    cursor.execute("SELECT * FROM payment")
    records = cursor.fetchall()

    if not records:
        print("No payments found.")
    for record in records:
        print(record)


def update_payment():
    pid = int(input("Enter payment ID: "))
    method = input("Enter new payment method: ")
    status = input("Enter new payment status: ")

    query = """
    UPDATE payment
    SET payment_method=%s, payment_status=%s
    WHERE payment_id=%s
    """
    cursor.execute(query, (method, status, pid))
    db.commit()

    if cursor.rowcount:
        print("Payment updated successfully!")
    else:
        print("Payment ID not found.")


def remove_payment():
    pid = int(input("Enter payment ID: "))

    cursor.execute(
        "DELETE FROM payment WHERE payment_id=%s", (pid,)
    )
    db.commit()

    if cursor.rowcount:
        print("Payment removed successfully!")
    else:
        print("Payment ID not found.")


def menu_payment():
    while True:
        print("\n--- Payment Menu ---")
        print("1. Add")
        print("2. View")
        print("3. Update")
        print("4. Remove")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_action(add_payment)
        elif choice == "2":
            run_action(view_payment)
        elif choice == "3":
            run_action(update_payment)
        elif choice == "4":
            run_action(remove_payment)
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


# ---------------- MAIN MENU ----------------

def main():
    while True:
        print("\n------------------------------------")
        print("   WELCOME TO THEATRE MANAGEMENT")
        print("------------------------------------")
        print("1. Movie Info")
        print("2. Shows Info")
        print("3. Customer Info")
        print("4. Booking Info")
        print("5. Screens Info")
        print("6. Payment Info")
        print("7. Exit")

        option = input("Enter your choice: ")

        if option == "1":
            menu_movie()
        elif option == "2":
            menu_shows()
        elif option == "3":
            menu_customers()
        elif option == "4":
            menu_booking()
        elif option == "5":
            menu_screen()
        elif option == "6":
            menu_payment()
        elif option == "7":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Please try again.")


try:
    main()
finally:
    cursor.close()
    db.close()