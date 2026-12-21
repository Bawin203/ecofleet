import storage
import vehicles as v_mod
import trips as t_mod
import analytics as a_mod

def main():
    vehicles = storage.load_vehicles()
    trips = storage.load_trips()
    print(f"Loaded {len(vehicles)} vehicles and {len(trips)} trips.")

    while True:
        print("\n=== ECOFLEET MANAGEMENT SYSTEM ===")
        print("1. Vehicle Fleet Management")
        print("2. Delivery Trip & Fuel Management")
        print("3. Fleet & Fuel Analytics")
        print("4. Generate Text Report")
        print("5. Save & Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            v_mod.vehicle_menu(vehicles, trips)
            storage.save_vehicles(vehicles)
        elif choice == "2":
            t_mod.trip_menu(vehicles, trips)
            storage.save_vehicles(vehicles)
            storage.save_trips(trips)
        elif choice == "3":
            a_mod.analytics_menu(vehicles, trips)
        elif choice == "4":
            storage.generate_text_report(vehicles, trips)
        elif choice == "5":
            storage.save_vehicles(vehicles)
            storage.save_trips(trips)
            print("All data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
