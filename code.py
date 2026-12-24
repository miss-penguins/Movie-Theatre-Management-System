import mysql.connector as con
import builtins
db= con.connect(host="localhost", user= "root", passwd="mysqlnova", database="theatre_management")
cursor= db.cursor()

#----------------------------------Movie-----------------------------------------#

def add_movie():
    mid= int(input("Enter movie ID: ")) # type: ignore
    name= input("enter movie name: ")  
    genre= input("enter the genre of movie: ")
    box=int(input("enter the total box office collection: "))
    rating=float(input("enter the overall rating of movie by customer's feedback: "))
    lang= input("enter tha language of the movie: ")
    query= "INSERT INTO movies VALUES(%s, %s,%s, %s, %s,%s)"
    data= (mid, name, genre, box, rating, lang)
    cursor.execute(query, data)
    db.commit()
    print("Movie added successfully")  # type: ignore

def view_movie():
    cursor.execute("SELECT * FROM movie")
    record= cursor.fetchall()
    for i in record:
        print(i)

def update_movie():
    mid= int(input("Enter movie ID: "))
    box=int(input("enter the total box office collection: "))
    query= "UPDATE movie SET total_box_office=%s WHERE movie_id=%s"
    cursor.execute(query, (box, mid))
    db.commit()
    print("movie is updated")

def delete_movie():
    mid= int(input("Enter movie ID: "))
    query= "DELETE FROM movie WHERE movie_id=%s"
    cursor.execute(query, mid)
    db.commit()
    print("movie deleted")

#main menu

def menu_movie():
    while True:
        print("----Movie Menu----")
        print("1. add")
        print("2. view")
        print("3. update")
        print("4. delete")
        print("5. exit")

        n=input("enter your choice: ")
        if n == "1":
            add_movie()
        elif n == "2":
            view_movie()
        elif n == "3":
            update_movie()
        elif n == "4":
            delete_movie()
        elif n == "5":
            break
        else:
            print("invalid input, try again")

#----------------------------------Movie-----------------------------------------#

#----------------------------------Shows-----------------------------------------#
def add_shows():
    sid= int(input("enter show id: "))
    mid= int(input("enter movie id: "))
    screen= int(input("enter screen id: "))
    show_date= input("enter date in (YYYY-MM-DD) format: ")
    show_time= input("enter time when show starts: ")
    price= float(input("enter price for ticket per persron: "))

    if price < 0:
        print("price can't be negative")
        return
    query= "INSERT INTO shows VALUES(%s, %s,%s, %s, %s,%s)"
    data=(sid, mid, screen, show_date, show_time, price)

    cursor.execute(query, data)
    db.commit()
    print("show added successfully")

def view_shows():
    cursor.execute("SELECT * FROM shows")
    records= cursor.fetchall()
    for i in records:
        print(i)
def update_show():
    sid= int(input("enter show id: "))
    price= float(input("enter new price of show: "))

    if price<0:
        print("price can't be negative")
        return
    query="UPDATE shows SET ticket_price=%s WHERE sid=%s"
    cursor.execute(query, (price, sid))
    db.commit()

def delete_show():
    sid= int(input("enter show id: "))
    query= "DELETE FROM shows WHERE sid=%s"
    cursor.execute(query, sid)
    db.commit()
    print("show deleted successfully")

def menu_shows():
    while True:
            print("----Show Menu----")
            print("1. add")
            print("2. view")
            print("3. update")
            print("4. delete")
            print("5. exit")

            o=input("enter your choice: ")

            if o=="1":
                add_shows()
            elif o=="2":
                view_shows()
            elif o=="3":
                update_show()
            elif o=="4":
                delete_show()
            elif o=="5":
                break
            else:
                print("invalid input, try again!")

#----------------------------------Shows-----------------------------------------#

#--------------------------------customers---------------------------------------#

def customer_add():
    c_id= int(input("enter customer id: "))
    cname= input("enter the name of the customer: ")
    phone= int(input("enter customer's phone number: "))
    email= input("enter customer's email ID: ")
    regis= input("enter the day the customer registered(YYYY-MM-DD): ")

    query= "INSERT INTO customer VALUES(%s, %s, %s, %s, %s)"
    data=(c_id, cname, phone, email, regis)
    cursor.execute(query, data)
    db.commit()
    print("customer added to database")

def customer_view():
    cursor.execute("SELECT * FROM customer")
    records= cursor.fetchall()
    for i in records:
        print(i)

def customer_update():
    c_id = int(input("enter the customer id: "))
    new_name = input("enter new customer name: ")
    new_phone = int(input("enter new phone number: "))
    new_email = input("enter new email id: ")

    query = "UPDATE customer SET customer_name=%s, phone=%s, email=%s WHERE customer_id=%s"
    data = (new_name, new_phone, new_email, c_id)
    cursor.execute(query, data)
    db.commit()

    if cursor.rowcount == 0:
        print("no customer found with that id")
    else:
        print("customer updated successfully!")

def customer_delete():
    c_id= int(input("enter customer id: "))
    query="DELETE FROM customer WHERE customer_id=%s"
    cursor.execute(query, c_id)
    db.commit()
    print("Customer deleted from database")

def menu_customers():
    while True:
            print("----Customer Menu----")
            print("1. add")
            print("2. view")
            print("3. update")
            print("4. delete")
            print("5. exit")

            p=input("enter your choice: ")

            if p=="1":
                customer_add()
            elif p=="2":
                customer_view()
            elif p=="3":
                customer_update()
            elif p=="4":
                customer_delete()
            elif p=="5":
                break
            else:
                print("invalid input, try again!")

#--------------------------------customers---------------------------------------#

#--------------------------------booking-----------------------------------------#

def do_booking():
    booking_id= int(input("enter booking id: "))
    c_id= int(input("enter customer id: "))
    sid= int(input("enter show id: "))
    no_ticket= int(input("enter the number of tickets bought: "))
    cost= float(input("enter total price: "))
    show_date= input("enter date in (YYYY-MM-DD) format: ")
    if not no_ticket <= 0:
        query="INSERT INTO booking VALUES(%s, %s, %s, %s, %s, %s)"
        data=(booking_id, c_id, sid, no_ticket, cost, show_date)
        cursor.execute(query, data)
        db.commit()
        print("Booking info added in database successfully!")

def view_booking():
    cursor.execute("SELECT * FROM booking")
    records= cursor.fetchall()
    for i in records:
        print(i)
def update_booking():
    booking_id = int(input("enter booking id: "))
    no_ticket = int(input("enter new number of tickets: "))
    cost = float(input("enter new total price: "))

    if no_ticket <= 0 or cost < 0:
        print("invalid number of tickets or price")
        return

    query = "UPDATE booking SET no_of_tickets=%s, total_cost=%s WHERE booking_id=%s"
    cursor.execute(query, (no_ticket, cost, booking_id))
    db.commit()
    print("booking updated successfully")

def cancel_booking():
    booking_id= int(input("enter booking id: "))
    query= "DELETE FROM booking WHERE booking_id=%s"
    cursor.execute(query, booking_id)
    db.commit()
    print("booking is cancelled")

def menu_booking():
    while True:
            print("----Booking Menu----")
            print("1. add")
            print("2. view")
            print("3. update")
            print("4. cancel")
            print("5. exit")

            p=input("enter your choice: ")

            if p=="1":
                do_booking()
            elif p=="2":
                view_booking()
            elif p=="3":
                update_booking()
            elif p=="4":
                cancel_booking()
            elif p=="5":
                break
            else:
                print("invalid input, try again!")

#--------------------------------booking-----------------------------------------#

#--------------------------------screens-----------------------------------------#

def add_screen():
    screen_id= int(input("enter screen id: "))
    screen_name= input("enter screen names: ")
    total_seats= int(input("enter total number of seats in screen: "))
    query= "INSERT INTO screen VALUES(%s,%s,%s)"
    data=(screen_id, screen_name, total_seats)
    cursor.execute(query, data)
    db.commit()
    print("screen added to database successfully")

def view_screen():
    cursor.execute("SELECT * FROM screen")
    records= cursor.fetchall()
    for i in records:
        print(i)

def update_screen():
    screen_id = int(input("enter screen id: "))
    screen_name = input("enter new screen name: ")
    total_seats = int(input("enter new total number of seats: "))

    if total_seats <= 0:
        print("seats must be more than 0")
        return

    query = "UPDATE screen SET screen_name=%s, total_seats=%s WHERE screen_id=%s"
    cursor.execute(query, (screen_name, total_seats, screen_id))
    db.commit()
    print("screen updated successfully")

def remove_screen():
    screen_id= int(input("enter screen id: "))
    query= "DELETE FROM screen WHERE screen_id=%s"
    cursor.execute(query, screen_id)
    db.commit()
    print("screen removed from database successfully")

def menu_screen():
    while True:
            print("----Screen Menu----")
            print("1. add")
            print("2. view")
            print("3. update")
            print("4. remove")
            print("5. exit")

            p=input("enter your choice: ")

            if p=="1":
                add_screen()
            elif p=="2":
                view_screen()
            elif p=="3":
                update_screen()
            elif p=="4":
                remove_screen()
            elif p=="5":
                break
            else:
                print("invalid input, try again!")

#--------------------------------screens-----------------------------------------#

#--------------------------------payment-----------------------------------------#

def add_payment():
    pid= int(input("enter pay id: "))
    booking_id= int(input("enter booking id: "))
    pay_method= input("enter payment method: ")
    pay_status= input("enter payment status: ")
    pay_date= input("enter the date of payment(YYYY-MM-DD): ")

    query= "INSERT INTO payment VALUES(%s, %s, %s, %s, %s)"
    data=(pid, booking_id, pay_method, pay_status, pay_date)
    cursor.execute(query, data)
    db.commit()
    print("payment info added in database successfully")

def view_payment():
    cursor.execute("SELECT * FROM payment")
    records= cursor.fetchall()
    for i in records:
        print(i)

def update_payment():
    pid = int(input("enter payment id: "))
    pay_method = input("enter new payment method: ")
    pay_status = input("enter new payment status: ")

    query = "UPDATE payment SET payment_method=%s, payment_status=%s WHERE payment_id=%s"
    cursor.execute(query, (pay_method, pay_status, pid))
    db.commit()
    print("payment info updated successfully")

def remove_payment():
    pid= int(input("enter payment id: "))
    query= "DELETE FROM payment WHERE payment_id=%s"
    cursor.execute(query, pid)
    db.commit()
    print("payment info is removed from database")

def menu_payment():
    while True:
            print("----Payment Menu----")
            print("1. add")
            print("2. view")
            print("3. update")
            print("4. remove")
            print("5. exit")

            p=input("enter your choice: ")

            if p=="1":
                add_payment()
            elif p=="2":
                view_payment()
            elif p=="3":
                update_payment()
            elif p=="4":
                remove_payment()
            elif p=="5":
                break
            else:
                print("invalid input, try again!")

#------------------------------------payment-------------------------------------------#


#------------------------------------MAIN MENU-----------------------------------------#
def main():
    while True:
        print("-------------------------------------------")
        print("!!!WELCOME TO THEATRE MANAGEMENT SYSTEM!!!")
        print("-------------------------------------------")

        print("1. Movie Info")
        print("2. Shows Info")
        print("3. Customer Info")
        print("4. Booking Info")
        print("5. Screens Info")
        print("6. Payment Info")
        print("7. Exit")

        option= input("enter your choice of info you want to see: ")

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
        elif option =="7":
            print("BYE")
            break
    db.close()

#------------------------------------MAIN MENU-----------------------------------------#

main()