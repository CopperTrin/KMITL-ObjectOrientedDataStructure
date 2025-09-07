import sys
from avl import Hotel, init_number_in_hotel, guest_coming_in, add, delete, all_room, search, search_empty, write_file_data

def main_menu():
    print("\n---- Hotel Management System ----")
    print("1. Initialize hotel with rooms")
    print("2. Add guest (cars, boats, airplanes, spaceships)")
    print("3. Add a room manually")
    print("4. Delete a room")
    print("5. Search for a room")
    print("6. Show all rooms")
    print("7. Search for empty rooms")
    print("8. Write room data to file")
    print("9. Exit")

def get_int_input(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return get_int_input(prompt)

def initialize_hotel(current_hotel):
    numbers = get_int_input("Enter the number of rooms to initialize: ")
    new_hotel, result = init_number_in_hotel(current_hotel, numbers)
    print(result["status"])
    print(f"Time: {result['time']}, Current Memory Usage: {result['Current Memory Usage']}, "
          f"Peak Memory Usage: {result['Peak Memory Usage']}, RSS: {result['RSS']}, VMS: {result['VMS']}")
    return new_hotel

def add_guests(current_hotel):
    cars = get_int_input("Enter the number of cars: ")
    boats = get_int_input("Enter the number of boats: ")
    airplanes = get_int_input("Enter the number of airplanes: ")
    spaceships = get_int_input("Enter the number of spaceships: ")
    new_hotel, result = guest_coming_in(current_hotel, cars, boats, airplanes, spaceships)
    print(result["status"])
    print(f"Time: {result['time']}, Current Memory Usage: {result['Current Memory Usage']}, "
          f"Peak Memory Usage: {result['Peak Memory Usage']}, RSS: {result['RSS']}, VMS: {result['VMS']}")
    return new_hotel

def add_room_manually(current_hotel):
    room_number = get_int_input("Enter room number to add: ")
    result = add(current_hotel, room_number)
    print(result.get("error", result["status"]))
    print(f"Time: {result['time']}, Current Memory Usage: {result['Current Memory Usage']}, "
          f"Peak Memory Usage: {result['Peak Memory Usage']}, RSS: {result['RSS']}, VMS: {result['VMS']}")
    return current_hotel

def delete_room(current_hotel):
    room_number = get_int_input("Enter room number to delete: ")
    result = delete(current_hotel, room_number)
    print(result.get("error", result["status"]))
    print(f"Time: {result['time']}, Current Memory Usage: {result['Current Memory Usage']}, "
          f"Peak Memory Usage: {result['Peak Memory Usage']}, RSS: {result['RSS']}, VMS: {result['VMS']}")
    return current_hotel

def search_room(current_hotel):
    room_number = get_int_input("Enter room number to search: ")
    result = search(current_hotel, room_number)
    print(result.get("error", result["status"]))
    print(f"Time: {result['time']}, Current Memory Usage: {result['Current Memory Usage']}, "
          f"Peak Memory Usage: {result['Peak Memory Usage']}, RSS: {result['RSS']}, VMS: {result['VMS']}")
    return current_hotel

def show_all_rooms(current_hotel):
    result = all_room(current_hotel)
    for key, value in result.items():
        if key not in ['time', 'Current Memory Usage', 'Peak Memory Usage', 'RSS', 'VMS']:
            print(f"{key}: {value}")
    print(f"Time: {result['time']}, Current Memory Usage: {result['Current Memory Usage']}, "
          f"Peak Memory Usage: {result['Peak Memory Usage']}, RSS: {result['RSS']}, VMS: {result['VMS']}")
    return current_hotel

def search_for_empty_rooms(current_hotel):
    result = search_empty(current_hotel)
    print(result["Empty room"])
    print(f"Time: {result['time']}, Current Memory Usage: {result['Current Memory Usage']}, "
          f"Peak Memory Usage: {result['Peak Memory Usage']}, RSS: {result['RSS']}, VMS: {result['VMS']}")
    return current_hotel

def write_data_to_file(current_hotel):
    write_file_data(current_hotel)
    print("Room data written to file 'room_data.txt'.")
    return current_hotel

if __name__ == "__main__":
    hotel = Hotel()

    while True:
        main_menu()
        choice = get_int_input("Choose an option: ")

        if choice == 1:
            hotel = initialize_hotel(hotel)
        elif choice == 2:
            hotel = add_guests(hotel)
        elif choice == 3:
            hotel = add_room_manually(hotel)
        elif choice == 4:
            hotel = delete_room(hotel)
        elif choice == 5:
            hotel = search_room(hotel)
        elif choice == 6:
            hotel = show_all_rooms(hotel)
        elif choice == 7:
            hotel = search_for_empty_rooms(hotel)
        elif choice == 8:
            hotel = write_data_to_file(hotel)
        elif choice == 9:
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")