from dashboard import HotelManager, Guest


class Hotel:
    def __init__(self):
        print("===== HOTEL MANAGEMENT SYSTEM =====")
        print("1. Hotel Manager")
        print("2. Guest")

        user_role = input("Select your role: ")

        if user_role == "1":
            self.manager_login()

        elif user_role == "2":
            self.guest_login()

        else:
            print("Invalid role!")

    def manager_login(self):
        name = input("Enter name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        if password != "1120":
            print("Invalid manager password!")
            return

        hotel_name = input("Enter hotel name: ")

        user = HotelManager(
            name, email, password, "Hotel Manager", hotel_name
        )

        user.login()
        user.details()

        while True:
            user.manager_menu()
            option = input("Select an option: ")

            if option == "1":
                user.add_room()

            elif option == "2":
                user.delete_room()

            elif option == "3":
                user.change_room_details()

            elif option == "4":
                user.change_prices()

            elif option == "5":
                user.change_booking_limits()

            elif option == "6":
                user.view_rooms()

            elif option == "7":
                user.view_requests()

            elif option == "8":
                user.update_booking_status()

            elif option == "9":
                user.logout()
                break

            else:
                print("Invalid option!")

    
    def guest_login(self):
        print("\n--- GUEST LOGIN ---")

        name = input("Enter name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        if password != "guest123":
            print("Invalid guest password!")
            return
        booking_id = "12730"

        user = Guest(name, email, password, "Guest", booking_id)

        user.login()
        user.details()

        while True:
            user.guest_menu()

            option = input("Enter your choice: ")

            if option == "1":
                user.view_rooms()

            elif option == "2":
                user.check_availability()

            elif option == "3":
                user.request_booking()

            elif option == "4":
                user.view_booking()

            elif option == "5":
                user.request_late_checkout()

            elif option == "6":
                user.view_bill()

            elif option == "7":
                user.logout()
                break

            else:
                print("Invalid option!")

u1 = Hotel()
