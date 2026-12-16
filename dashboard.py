
from datetime import datetime


class User:
    def __init__(self, name, email, password, role):
        self.name = name
        self.email = email
        self.password = password
        self.role = role

    def details(self):
        print("Name:", self.name)
        print("Email:", self.email)
        print("Role:", self.role)

    def login(self):
        print("\n--- LOGIN DETAILS ---")
        self.details()
        print("Login Time:", datetime.now())
        print("User logged in successfully!")

    def logout(self):
        print("\nLogout Time:", datetime.now())
        print("Name:", self.name)
        print("User logged out successfully!")


class HotelManager(User):

    def __init__(self, name, email, password, role, hotel_name):
        super().__init__(name, email, password, role)

        self.hotel_name = hotel_name

        self.menu = [
            "Add Room",
            "Delete Room",
            "Change Room Details",
            "Change Room Prices",
            "Change Booking Limits",
            "View Rooms",
            "View Booking Requests",
            "Update Booking Status",
            "Logout"
        ]

    def details(self):
        super().details()
        print("Hotel Name:", self.hotel_name)

    def manager_menu(self):
        print("\n--- HOTEL MANAGER MENU ---")

        for i, item in enumerate(self.menu, 1):
            print(i, item)

    def view_rooms(self):
        print("\n--- HOTEL ROOMS ---")

        try:
            with open("hotel.txt", "r") as file:
                found = False

                for room in file:
                    details = room.strip().split(",")

                    if len(details) == 4:
                        found = True
                        print("Room Number:", details[0])
                        print("Room Type:", details[1])
                        print("Price:", details[2])
                        print("Booking Limit:", details[3])
                        print("------------------")

                if not found:
                    print("No rooms available!")

        except FileNotFoundError:
            print("hotel.txt not found!")

    def add_room(self):
        room_no = input("Enter room number: ")
        room_type = input("Enter room type: ")
        price = input("Enter price per night: ")
        limit = input("Enter booking limit: ")

        try:
            if float(price) <= 0 or int(limit) <= 0:
                print("Price and limit must be greater than zero!")
                return
        except ValueError:
            print("Enter valid price and limit!")
            return

        try:
            with open("hotel.txt", "r") as file:
                for room in file:
                    details = room.strip().split(",")

                    if details[0] == room_no:
                        print("Room already exists!")
                        return
        except FileNotFoundError:
            pass

        with open("hotel.txt", "a") as file:
            file.write(
                f"{room_no},{room_type},{price},{limit}\n"
            )

        print("Room added successfully!")

    def delete_room(self):
        room_no = input("Enter room number: ")

        try:
            with open("hotel.txt", "r") as file:
                rooms = file.readlines()
        except FileNotFoundError:
            print("hotel.txt not found!")
            return

        found = False

        with open("hotel.txt", "w") as file:
            for room in rooms:
                details = room.strip().split(",")

                if details[0] == room_no:
                    found = True
                else:
                    file.write(room)

        if found:
            print("Room deleted successfully!")
        else:
            print("Room not found!")

    def update_room(self, room_no, index, value):
        try:
            with open("hotel.txt", "r") as file:
                rooms = file.readlines()
        except FileNotFoundError:
            print("hotel.txt not found!")
            return False

        found = False

        with open("hotel.txt", "w") as file:
            for room in rooms:
                details = room.strip().split(",")

                if len(details) == 4 and details[0] == room_no:
                    details[index] = value
                    found = True

                file.write(",".join(details) + "\n")

        return found

    def change_room_details(self):
        room_no = input("Enter room number: ")
        new_type = input("Enter new room type: ")

        if self.update_room(room_no, 1, new_type):
            print("Room details updated!")
        else:
            print("Room not found!")

    def change_prices(self):
        room_no = input("Enter room number: ")
        new_price = input("Enter new price: ")

        try:
            if float(new_price) <= 0:
                print("Price must be greater than zero!")
                return
        except ValueError:
            print("Invalid price!")
            return

        if self.update_room(room_no, 2, new_price):
            print("Price updated!")
        else:
            print("Room not found!")

    def change_booking_limits(self):
        room_no = input("Enter room number: ")
        new_limit = input("Enter new limit: ")

        try:
            if int(new_limit) <= 0:
                print("Limit must be greater than zero!")
                return
        except ValueError:
            print("Invalid limit!")
            return

        if self.update_room(room_no, 3, new_limit):
            print("Booking limit updated!")
        else:
            print("Room not found!")

    def view_requests(self):
        print("\n--- BOOKING REQUESTS ---")

        try:
            with open("requests.txt", "r") as file:
                found = False

                for booking in file:
                    details = booking.strip().split(",")

                    if len(details) >= 8:
                        found = True

                        print("\nBooking ID:", details[0])
                        print("Email:", details[1])
                        print("Guest:", details[2])
                        print("Room:", details[3])
                        print("Check-in:", details[4])
                        print("Check-out:", details[5])
                        print("Request Time:", details[6])
                        print("Status:", details[7])

                        if len(details) > 8:
                            print("Extra Request:", ",".join(details[8:]))

                if not found:
                    print("No requests found!")

        except FileNotFoundError:
            print("No booking requests found!")

    def update_booking_status(self):
        booking_id = input("Enter booking ID: ")
        status = input("Enter status (Approved/Rejected): ").lower()

        if status not in ["approved", "rejected"]:
            print("Invalid status!")
            return

        try:
            with open("requests.txt", "r") as file:
                bookings = file.readlines()
        except FileNotFoundError:
            print("No booking records found!")
            return

        found = False

        with open("requests.txt", "w") as file:
            for booking in bookings:
                details = booking.rstrip("\n").split(",")

                if len(details) >= 8 and details[0] == booking_id:
                    details[7] = status.capitalize()
                    found = True

                file.write(",".join(details) + "\n")

        if found:
            print("Booking status updated!")
        else:
            print("Booking not found!")


class Guest(User):

    def __init__(self, name, email, password, role, booking_id=""):
        super().__init__(name, email, password, role)

        self.booking_id = booking_id

        # Automatically creates requests.txt if it does not exist
        with open("requests.txt", "a") as file:
            pass

        self.menu = [
            "View Rooms",
            "Check Availability",
            "Request Booking",
            "View Booking",
            "Request Late Checkout",
            "View Bill",
            "Logout"
        ]

    def details(self):
        super().details()

        if self.booking_id:
            print("Booking ID:", self.booking_id)

    def guest_menu(self):
        print("\n--- GUEST MENU ---")

        for i, item in enumerate(self.menu, 1):
            print(i, item)

    def view_rooms(self):
        print("\n--- AVAILABLE ROOMS ---")

        try:
            with open("hotel.txt", "r") as file:
                found = False

                for room in file:
                    details = room.strip().split(",")

                    if len(details) == 4:
                        found = True
                        print("Room:", details[0])
                        print("Type:", details[1])
                        print("Price per night:", details[2])
                        print("Booking Limit:", details[3])
                        print("------------------")

                if not found:
                    print("No rooms available!")

        except FileNotFoundError:
            print("hotel.txt not found!")

    def valid_dates(self, check_in, check_out):
        try:
            start = datetime.strptime(check_in, "%Y-%m-%d")
            end = datetime.strptime(check_out, "%Y-%m-%d")

            if end <= start:
                print("Invalid dates!")
                return False

            return True

        except ValueError:
            print("Invalid date format!")
            return False

    def check_availability(self):
        room_no = input("Enter room number: ")
        check_in = input("Check-in date (YYYY-MM-DD): ")
        check_out = input("Check-out date (YYYY-MM-DD): ")

        if not self.valid_dates(check_in, check_out):
            return

        try:
            with open("hotel.txt", "r") as file:
                for room in file:
                    details = room.strip().split(",")

                    if len(details) == 4 and details[0] == room_no:
                        print("Room exists!")
                        print("Room Type:", details[1])
                        print("Price:", details[2])
                        print("You can request a booking.")
                        return

            print("Room not found!")

        except FileNotFoundError:
            print("hotel.txt not found!")

    def request_booking(self):
        room_no = input("Enter room number: ")
        check_in = input("Check-in date (YYYY-MM-DD): ")
        check_out = input("Check-out date (YYYY-MM-DD): ")

        if not self.valid_dates(check_in, check_out):
            return

        try:
            with open("hotel.txt", "r") as file:
                room_found = False

                for room in file:
                    details = room.strip().split(",")

                    if len(details) == 4 and details[0] == room_no:
                        room_found = True
                        break

        except FileNotFoundError:
            print("hotel.txt not found!")
            return

        if not room_found:
            print("Room not found!")
            return

        booking_id = "B" + datetime.now().strftime("%Y%m%d%H%M%S%f")
        request_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("requests.txt", "a") as file:
            file.write(
                f"{booking_id},{self.email},{self.name},"
                f"{room_no},{check_in},{check_out},"
                f"{request_time},Pending\n"
            )

        self.booking_id = booking_id

        print("Booking request submitted!")
        print("Booking ID:", booking_id)
        print("Status: Pending")

    def view_booking(self):
        try:
            with open("requests.txt", "r") as file:
                found = False

                for booking in file:
                    details = booking.strip().split(",")

                    if len(details) >= 8 and details[1] == self.email:
                        found = True

                        print("\nBooking ID:", details[0])
                        print("Room:", details[3])
                        print("Check-in:", details[4])
                        print("Check-out:", details[5])
                        print("Request Time:", details[6])
                        print("Status:", details[7])

                if not found:
                    print("No bookings found!")

        except FileNotFoundError:
            print("No booking records found!")

    def request_late_checkout(self):
        booking_id = input("Enter booking ID: ")
        requested_time = input("Enter requested time (HH:MM): ")

        try:
            datetime.strptime(requested_time, "%H:%M")
        except ValueError:
            print("Invalid time!")
            return

        try:
            with open("requests.txt", "r") as file:
                bookings = file.readlines()
        except FileNotFoundError:
            print("No booking records found!")
            return

        found = False

        with open("requests.txt", "w") as file:
            for booking in bookings:
                details = booking.rstrip("\n").split(",")

                if (len(details) >= 8 and
                        details[0] == booking_id and
                        details[1] == self.email):

                    if len(details) > 8:
                        details[8] = "Late checkout requested: " + requested_time
                    else:
                        details.append("Late checkout requested: " + requested_time)

                    found = True

                file.write(",".join(details) + "\n")

        if found:
            print("Late checkout request submitted!")
        else:
            print("Booking not found!")

    def view_bill(self):
        booking_id = input("Enter booking ID: ")

        try:
            with open("requests.txt", "r") as file:
                bookings = file.readlines()
        except FileNotFoundError:
            print("No booking records found!")
            return

        selected = None

        for booking in bookings:
            details = booking.strip().split(",")

            if (len(details) >= 8 and
                    details[0] == booking_id and
                    details[1] == self.email):
                selected = details
                break

        if selected is None:
            print("Booking not found!")
            return

        if selected[7] != "Approved":
            print("Booking must be approved before viewing the bill!")
            return

        try:
            start = datetime.strptime(selected[4], "%Y-%m-%d")
            end = datetime.strptime(selected[5], "%Y-%m-%d")
            nights = (end - start).days

            with open("hotel.txt", "r") as file:
                for room in file:
                    details = room.strip().split(",")

                    if len(details) == 4 and details[0] == selected[3]:
                        price = float(details[2])
                        total = nights * price

                        print("\n--- BILL DETAILS ---")
                        print("Booking ID:", selected[0])
                        print("Room:", selected[3])
                        print("Nights:", nights)
                        print("Price per night:", price)
                        print("Total Amount:", total)
                        return

            print("Room details not found!")

        except (ValueError, FileNotFoundError):
            print("Unable to calculate bill!")
