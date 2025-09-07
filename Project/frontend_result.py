import tkinter as tk
from tkinter import ttk
from avl import Hotel, init_number_in_hotel, guest_coming_in, add, delete, all_room, search, search_empty, write_file_data

hotel = Hotel()

def show_main_menu():
    clear_frames()
    main_frame = tk.Frame(window)
    main_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(main_frame, text="The Infinite Hotel Paradox", font=("Arial", 24)).pack(pady=20)

    buttons = [
        ("Initialize Hotel", init_hotel),
        ("Add Guests", guest_coming),
        ("Add Specific Room", add_guest),
        ("Delete Room", delete_room),
        ("View All Rooms", view_all_rooms),
        ("Search Room", search_room),
        ("Search Empty Rooms", search_empty_room),
        ("Write Room Data to File", write_data_to_file)
    ]

    for text, command in buttons:
        tk.Button(main_frame, text=text, command=command, width=30).pack(pady=5)

def display_result(result):
    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, f"Status: {result.get('status', result.get('error', 'N/A'))}\n")
    result_text.insert(tk.END, f"Time: {result.get('time', 'N/A')}\n")
    result_text.insert(tk.END, f"Current Memory Usage: {result.get('Current Memory Usage', 'N/A')}\n")
    result_text.insert(tk.END, f"Peak Memory Usage: {result.get('Peak Memory Usage', 'N/A')}\n")
    result_text.insert(tk.END, f"RSS: {result.get('RSS', 'N/A')}\n")
    result_text.insert(tk.END, f"VMS: {result.get('VMS', 'N/A')}\n")

def init_hotel():
    clear_frames()
    init_frame = tk.Frame(window)
    init_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(init_frame, text="Initialize Hotel", font=("Arial", 16)).pack(pady=10)
    tk.Label(init_frame, text="Enter the number of rooms:").pack(pady=5)
    room_number_entry = tk.Entry(init_frame)
    room_number_entry.pack(pady=5)

    def submit_init():
        try:
            number = int(room_number_entry.get())
            if number > 0:
                global hotel  
                hotel, result = init_number_in_hotel(hotel, number)
                display_result(result)
            else:
                display_result({"error": "Please enter a positive integer."})
        except ValueError:
            display_result({"error": "Please enter a valid integer."})
        except Exception as e:
            display_result({"error": str(e)})

    tk.Button(init_frame, text="Submit", command=submit_init).pack(pady=10)
    tk.Button(init_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    global result_text
    result_text = tk.Text(init_frame, height=10, width=50)
    result_text.pack(pady=10)

def guest_coming():
    clear_frames()
    guest_frame = tk.Frame(window)
    guest_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(guest_frame, text="Enter Guest Details", font=("Arial", 16)).pack(pady=10)

    entries = []
    for label in ["Cars per Boat:", "Boats per Airplane:", "Airplanes per Spaceship:", "Spaceships in Army:"]:
        tk.Label(guest_frame, text=label).pack(pady=5)
        entry = tk.Entry(guest_frame)
        entry.pack(pady=5)
        entries.append(entry)

    def submit_values():
        try:
            values = [int(entry.get()) for entry in entries]
            if all(value > 0 for value in values):
                global hotel
                hotel, result = guest_coming_in(hotel, *values)
                display_result(result)
            else:
                display_result({"error": "Please enter positive integers for all fields."})
        except ValueError:
            display_result({"error": "Please enter valid integers."})
        except Exception as e:
            display_result({"error": str(e)})

    tk.Button(guest_frame, text="Submit", command=submit_values).pack(pady=10)
    tk.Button(guest_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    global result_text
    result_text = tk.Text(guest_frame, height=10, width=50)
    result_text.pack(pady=10)

def add_guest():
    clear_frames()
    add_guest_frame = tk.Frame(window)
    add_guest_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(add_guest_frame, text="Add Specific Room", font=("Arial", 16)).pack(pady=10)
    tk.Label(add_guest_frame, text="Enter Room Number:").pack(pady=5)
    room_number_entry = tk.Entry(add_guest_frame)
    room_number_entry.pack(pady=5)

    def submit_add_guest():
        try:
            room_number = int(room_number_entry.get())
            if room_number > 0:
                result = add(hotel, room_number)
                display_result(result)
            else:
                display_result({"error": "Please enter a positive integer."})
        except ValueError:
            display_result({"error": "Please enter a valid room number."})
        except Exception as e:
            display_result({"error": str(e)})

    tk.Button(add_guest_frame, text="Add Guest", command=submit_add_guest).pack(pady=10)
    tk.Button(add_guest_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    global result_text
    result_text = tk.Text(add_guest_frame, height=10, width=50)
    result_text.pack(pady=10)

def delete_room():
    clear_frames()
    delete_room_frame = tk.Frame(window)
    delete_room_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(delete_room_frame, text="Delete Room", font=("Arial", 16)).pack(pady=10)
    tk.Label(delete_room_frame, text="Enter Room Number to Delete:").pack(pady=5)
    room_number_entry = tk.Entry(delete_room_frame)
    room_number_entry.pack(pady=5)

    def submit_delete_room():
        try:
            room_number = int(room_number_entry.get())
            if room_number > 0:
                result = delete(hotel, room_number)
                display_result(result)
            else:
                display_result({"error": "Please enter a positive integer."})
        except ValueError:
            display_result({"error": "Please enter a valid room number."})
        except Exception as e:
            display_result({"error": str(e)})

    tk.Button(delete_room_frame, text="Delete Room", command=submit_delete_room).pack(pady=10)
    tk.Button(delete_room_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    global result_text
    result_text = tk.Text(delete_room_frame, height=10, width=50)
    result_text.pack(pady=10)

def view_all_rooms():
    clear_frames()
    rooms_frame = tk.Frame(window)
    rooms_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(rooms_frame, text="All Rooms:", font=("Arial", 16)).pack(pady=10)

    rooms = all_room(hotel)
    tree = ttk.Treeview(rooms_frame, columns=("Room Number", "Path"), show='headings')
    tree.heading("Room Number", text="Room Number")
    tree.heading("Path", text="Path")
    tree.column("Room Number", anchor="center", width=100)
    tree.column("Path", anchor="w", width=280)
    
    scrollbar = ttk.Scrollbar(rooms_frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    tree.pack(fill=tk.BOTH, expand=True)

    for room_num, path in rooms.items():
        tree.insert("", tk.END, values=(room_num, path))

    tk.Button(rooms_frame, text="Back to Main", command=show_main_menu).pack(pady=10)

def search_room():
    clear_frames()
    search_room_frame = tk.Frame(window)
    search_room_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(search_room_frame, text="Search Room", font=("Arial", 16)).pack(pady=10)
    tk.Label(search_room_frame, text="Enter Room Number to Search:").pack(pady=5)
    room_number_entry = tk.Entry(search_room_frame)
    room_number_entry.pack(pady=5)

    def submit_search_room():
        try:
            room_number = int(room_number_entry.get())
            if room_number > 0:
                result = search(hotel, room_number)
                display_result(result)
            else:
                display_result({"error": "Please enter a positive integer."})
        except ValueError:
            display_result({"error": "Please enter a valid room number."})
        except Exception as e:
            display_result({"error": str(e)})

    tk.Button(search_room_frame, text="Search Room", command=submit_search_room).pack(pady=10)
    tk.Button(search_room_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    global result_text
    result_text = tk.Text(search_room_frame, height=10, width=50)
    result_text.pack(pady=10)

def search_empty_room():
    clear_frames()
    empty_room_frame = tk.Frame(window)
    empty_room_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(empty_room_frame, text="Search Empty Rooms", font=("Arial", 16)).pack(pady=10)

    def submit_search_empty():
        try:
            result = search_empty(hotel)  
            empty_rooms = result.get("Empty room", "0 room")
            display_result({**result, "status": f"There are {empty_rooms}."})
        except Exception as e:
            display_result({"error": str(e)})

    tk.Button(empty_room_frame, text="Search Empty Rooms", command=submit_search_empty).pack(pady=10)
    tk.Button(empty_room_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    global result_text
    result_text = tk.Text(empty_room_frame, height=10, width=50)
    result_text.pack(pady=10)

def write_data_to_file():
    clear_frames()
    write_data_frame = tk.Frame(window)
    write_data_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(write_data_frame, text="Write Room Data to File", font=("Arial", 16)).pack(pady=10)

    def submit_write_data():
        try:
            write_file_data(hotel) 
            display_result({"status": "Room data written successfully to room_data.txt!"})
        except Exception as e:
            display_result({"error": str(e)})

    tk.Button(write_data_frame, text="Write Data to File", command=submit_write_data).pack(pady=10)
    tk.Button(write_data_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    global result_text
    result_text = tk.Text(write_data_frame, height=10, width=50)
    result_text.pack(pady=10)

def clear_frames():
    for widget in window.winfo_children():
        widget.destroy()

window = tk.Tk()
window.title("Infinite Hotel Paradox")
window.geometry("600x400")  # Increased window size to accommodate result display

show_main_menu()

window.mainloop()