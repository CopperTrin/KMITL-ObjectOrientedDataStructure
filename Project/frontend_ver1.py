import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from avl import Hotel, init_number_in_hotel, guest_coming_in, add, delete, all_room, search, search_empty, write_file_data

hotel = Hotel()
def show_main_menu():
    clear_frames()  # Clear existing frames before showing the new one
    main_frame = tk.Frame(window)
    main_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(main_frame, text="The Infinite Hotel Paradox", font=("Arial", 24)).pack(pady=20)

    # Add buttons for main menu
    tk.Button(main_frame, text="Initialize Hotel", command=init_hotel, width=30).pack(pady=10)
    tk.Button(main_frame, text="Add Guests", command=guest_coming, width=30).pack(pady=10)
    tk.Button(main_frame, text="Add Specific Room", command=add_guest, width=30).pack(pady=10)
    tk.Button(main_frame, text="Delete Room", command=delete_room, width=30).pack(pady=10)
    tk.Button(main_frame, text="View All Rooms", command=view_all_rooms, width=30).pack(pady=10)
    tk.Button(main_frame, text="Search Room", command=search_room, width=30).pack(pady=10)
    tk.Button(main_frame, text="Search Empty Rooms", command=search_empty_room, width=30).pack(pady=10)
    tk.Button(main_frame, text="Write Room Data to File", command=write_data_to_file, width=30).pack(pady=10)


def init_hotel():
    clear_frames()  # Clear existing frames before showing the new one
    init_frame = tk.Frame(window)
    init_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(init_frame, text="Initialize Hotel", font=("Arial", 16)).pack(pady=10)

    tk.Label(init_frame, text="Enter the number of rooms:").pack(pady=5)
    room_number_entry = tk.Entry(init_frame)
    room_number_entry.pack(pady=5)

    def submit_init():
        try:
            number = int(room_number_entry.get())
            if number:
                global hotel  
                hotel, result = init_number_in_hotel(hotel, number)
                messagebox.showinfo("Success", 
                                    f"{result.get('status')}\n"
                                    f"Time: {result.get('time')}\n"
                                    f"Current Memory Usage: {result.get('Current Memory Usage')}\n"
                                    f"Peak Memory Usage: {result.get('Peak Memory Usage')}\n"
                                    f"RSS: {result.get('RSS')}\n"
                                    f"VMS: {result.get('VMS')}")
                clear_frames()  # Clear the frame after initialization
                show_main_menu()  # Show the main menu again
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(init_frame, text="Submit", command=submit_init).pack(pady=10)
    tk.Button(init_frame, text="Back to Main", command=show_main_menu).pack(pady=5)  # Button to return to main menu

def guest_coming():
    clear_frames()  # Clear existing frames before showing the new one
    guest_frame = tk.Frame(window)
    guest_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(guest_frame, text="Enter Guest Details", font=("Arial", 16)).pack(pady=10)

    tk.Label(guest_frame, text="Cars per Boat:").pack(pady=5)
    car_in_boat_entry = tk.Entry(guest_frame)
    car_in_boat_entry.pack(pady=5)

    tk.Label(guest_frame, text="Boats per Airplane:").pack(pady=5)
    boat_in_airplane_entry = tk.Entry(guest_frame)
    boat_in_airplane_entry.pack(pady=5)

    tk.Label(guest_frame, text="Airplanes per Spaceship:").pack(pady=5)
    airplane_in_spaceship_entry = tk.Entry(guest_frame)
    airplane_in_spaceship_entry.pack(pady=5)

    tk.Label(guest_frame, text="Spaceships in Army:").pack(pady=5)
    spaceship_in_army_entry = tk.Entry(guest_frame)
    spaceship_in_army_entry.pack(pady=5)

    def submit_values():
        try:
            car_in_boat = int(car_in_boat_entry.get())
            boat_in_airplane = int(boat_in_airplane_entry.get())
            airplane_in_spaceship = int(airplane_in_spaceship_entry.get())
            spaceship_in_army = int(spaceship_in_army_entry.get())

            if car_in_boat and boat_in_airplane and airplane_in_spaceship and spaceship_in_army:
                global hotel
                hotel, result = guest_coming_in(hotel, car_in_boat, boat_in_airplane, airplane_in_spaceship, spaceship_in_army)
                
                messagebox.showinfo("Success", 
                                    f"{result.get('status')}\n"
                                    f"Time: {result.get('time')}\n"
                                    f"Current Memory Usage: {result.get('Current Memory Usage')}\n"
                                    f"Peak Memory Usage: {result.get('Peak Memory Usage')}\n"
                                    f"RSS: {result.get('RSS')}\n"
                                    f"VMS: {result.get('VMS')}")
                clear_frames()  # Clear the frame after successful submission
                show_main_menu()  # Return to main menu
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid integers.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(guest_frame, text="Submit", command=submit_values).pack(pady=10)
    tk.Button(guest_frame, text="Back to Main", command=show_main_menu).pack(pady=5)

    # Create guest coming frame
    clear_frames()
    guest_frame = tk.Frame(window)
    guest_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(guest_frame, text="Cars per Boat:").grid(row=0, column=0, padx=10, pady=5, sticky='w')
    car_in_boat_entry = tk.Entry(guest_frame)
    car_in_boat_entry.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(guest_frame, text="Boats per Airplane:").grid(row=1, column=0, padx=10, pady=5, sticky='w')
    boat_in_airplane_entry = tk.Entry(guest_frame)
    boat_in_airplane_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(guest_frame, text="Airplanes per Spaceship:").grid(row=2, column=0, padx=10, pady=5, sticky='w')
    airplane_in_spaceship_entry = tk.Entry(guest_frame)
    airplane_in_spaceship_entry.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(guest_frame, text="Spaceships in Army:").grid(row=3, column=0, padx=10, pady=5, sticky='w')
    spaceship_in_army_entry = tk.Entry(guest_frame)
    spaceship_in_army_entry.grid(row=3, column=1, padx=10, pady=5)

    tk.Button(guest_frame, text="Submit", command=submit_values).grid(row=4, column=0, columnspan=2, pady=10)
    tk.Button(guest_frame, text="Back to Main", command=show_main_page).grid(row=5, column=0, columnspan=2, pady=10)

    car_in_boat_entry.focus()

def add_guest():
    def submit_add_guest():
        try:
            room_number = int(room_number_entry.get())
            result = add(hotel, room_number)
            messagebox.showinfo("Result", 
                                f"{result.get('status') or result.get('error')}\n"
                                f"Time: {result.get('time')}\n"
                                f"Current Memory Usage: {result.get('Current Memory Usage')}\n"
                                f"Peak Memory Usage: {result.get('Peak Memory Usage')}\n"
                                f"RSS: {result.get('RSS')}\n"
                                f"VMS: {result.get('VMS')}")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid room number.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    clear_frames()
    add_guest_frame = tk.Frame(window)
    add_guest_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(add_guest_frame, text="Enter Room Number:").pack(pady=10)
    room_number_entry = tk.Entry(add_guest_frame)
    room_number_entry.pack(pady=5)

    tk.Button(add_guest_frame, text="Add Guest", command=submit_add_guest).pack(pady=10)
    tk.Button(add_guest_frame, text="Back to Main", command=show_main_page).pack(pady=10)

def delete_room():
    def submit_delete_room():
        try:
            room_number = int(room_number_entry.get())
            result = delete(hotel, room_number)
            messagebox.showinfo("Result", 
                                f"{result.get('status') or result.get('error')}\n"
                                f"Time: {result.get('time')}\n"
                                f"Current Memory Usage: {result.get('Current Memory Usage')}\n"
                                f"Peak Memory Usage: {result.get('Peak Memory Usage')}\n"
                                f"RSS: {result.get('RSS')}\n"
                                f"VMS: {result.get('VMS')}")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid room number.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    clear_frames()
    delete_room_frame = tk.Frame(window)
    delete_room_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(delete_room_frame, text="Enter Room Number to Delete:").pack(pady=10)
    room_number_entry = tk.Entry(delete_room_frame)
    room_number_entry.pack(pady=5)

    tk.Button(delete_room_frame, text="Delete Room", command=submit_delete_room).pack(pady=10)
    tk.Button(delete_room_frame, text="Back to Main", command=show_main_page).pack(pady=10)

def view_all_rooms():
    clear_frames()
    rooms_frame = tk.Frame(window)
    rooms_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(rooms_frame, text="All Rooms:").pack(pady=10)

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

    tk.Button(rooms_frame, text="Back to Main", command=show_main_page).pack(pady=10)

def search_room():
    def submit_search_room():
        try:
            room_number = int(room_number_entry.get())
            result = search(hotel, room_number)
            messagebox.showinfo("Result", 
                                f"{result.get('status') or result.get('error')}\n"
                                f"Time: {result.get('time')}\n"
                                f"Current Memory Usage: {result.get('Current Memory Usage')}\n"
                                f"Peak Memory Usage: {result.get('Peak Memory Usage')}\n"
                                f"RSS: {result.get('RSS')}\n"
                                f"VMS: {result.get('VMS')}")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid room number.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    clear_frames()
    search_room_frame = tk.Frame(window)
    search_room_frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(search_room_frame, text="Enter Room Number to Search:").pack(pady=10)
    room_number_entry = tk.Entry(search_room_frame)
    room_number_entry.pack(pady=5)

    tk.Button(search_room_frame, text="Search Room", command=submit_search_room).pack(pady=10)
    tk.Button(search_room_frame, text="Back to Main", command=show_main_page).pack(pady=10)

def search_empty_room():
    try:
        result = search_empty(hotel)  
        empty_rooms = result.get("Empty room", "0 room")
        messagebox.showinfo("Empty Rooms", 
                            f"There are {empty_rooms}.\n"
                            f"Time: {result.get('time')}\n"
                            f"Current Memory Usage: {result.get('Current Memory Usage')}\n"
                            f"Peak Memory Usage: {result.get('Peak Memory Usage')}\n"
                            f"RSS: {result.get('RSS')}\n"
                            f"VMS: {result.get('VMS')}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def write_data_to_file():
    try:
        write_file_data(hotel) 
        messagebox.showinfo("Success", "Room data written successfully to room_data.txt!")  
    except Exception as e:
        messagebox.showerror("Error", str(e))

def clear_frames():
    """Clear all frames from the main window."""
    for widget in window.winfo_children():
        widget.destroy()

def show_main_page():
    clear_frames()
    title_label = tk.Label(window, text="The Infinite Hotel Paradox", font=("Helvetica", 16))
    title_label.pack(pady=20)

    button_width = 30
    tk.Button(window, text="Initialize Hotel", command=init_hotel, width=button_width).pack(pady=5)
    tk.Button(window, text="Add Guests", command=guest_coming, width=button_width).pack(pady=5)
    tk.Button(window, text="Add Specific Room", command=add_guest, width=button_width).pack(pady=5)
    tk.Button(window, text="Delete Room", command=delete_room, width=button_width).pack(pady=5)
    tk.Button(window, text="View All Rooms", command=view_all_rooms, width=button_width).pack(pady=5)
    tk.Button(window, text="Search Room", command=search_room, width=button_width).pack(pady=5)
    tk.Button(window, text="Search Empty Rooms", command=search_empty_room, width=button_width).pack(pady=5)
    tk.Button(window, text="Write Room Data to File", command=write_data_to_file, width=button_width).pack(pady=5)

window = tk.Tk()
window.title("Infinite Hotel Paradox")
window.geometry("400x400")

show_main_page()

# Start the Tkinter event loop
window.mainloop()