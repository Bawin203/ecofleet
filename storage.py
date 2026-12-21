import csv
import json
from vehicles import Vehicle, Trip

def save_vehicles(vehicles, filename="vehicles.csv"):
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["vehicle_id", "reg_no", "v_type", "fuel_type", "capacity", "odometer", "status"])
        for v in vehicles.values():
            writer.writerow([
                v.vehicle_id, v.reg_no, v.v_type,
                v.fuel_type, v.capacity, v.odometer, v.status
            ])

def load_vehicles(filename="vehicles.csv"):
    vehicles = {}
    try:
        with open(filename, mode="r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)
            for row in reader:
                if len(row) == 7:
                    v = Vehicle(
                        row[0], row[1], row[2], row[3],
                        float(row[4]), float(row[5]), row[6]
                    )
                    vehicles[v.vehicle_id] = v
    except FileNotFoundError:
        pass
    return vehicles

def save_trips(trips, filename="trips.json"):
    data = []
    for t in trips:
        data.append({
            "trip_id": t.trip_id,
            "vehicle_id": t.vehicle_id,
            "driver_name": t.driver_name,
            "source": t.source,
            "destination": t.destination,
            "distance": t.distance,
            "fuel_consumed": t.fuel_consumed,
            "fuel_cost": t.fuel_cost,
            "trip_date": t.trip_date
        })
    with open(filename, mode="w") as file:
        json.dump(data, file, indent=4)

def load_trips(filename="trips.json"):
    trips = []
    try:
        with open(filename, mode="r") as file:
            data = json.load(file)
            for item in data:
                t = Trip(
                    item["trip_id"], item["vehicle_id"], item["driver_name"],
                    item["source"], item["destination"], float(item["distance"]),
                    float(item["fuel_consumed"]), float(item["fuel_cost"]), item["trip_date"]
                )
                trips.append(t)
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return trips

def generate_text_report(vehicles, trips, filename="fleet_report.txt", maint_threshold=5000):
    total_vehicles = len(vehicles)
    total_trips = len(trips)
    total_distance = sum(t.distance for t in trips)
    total_fuel = sum(t.fuel_consumed for t in trips)
    total_expense = sum(t.fuel_consumed * t.fuel_cost for t in trips)

    fuel_by_vehicle = {}
    dist_by_vehicle = {}
    for t in trips:
        fuel_by_vehicle[t.vehicle_id] = fuel_by_vehicle.get(t.vehicle_id, 0) + t.fuel_consumed
        dist_by_vehicle[t.vehicle_id] = dist_by_vehicle.get(t.vehicle_id, 0) + t.distance

    if fuel_by_vehicle:
        highest_vid = max(fuel_by_vehicle, key=fuel_by_vehicle.get)
        highest_fuel_str = f"{highest_vid} ({fuel_by_vehicle[highest_vid]:.2f} units)"
    else:
        highest_fuel_str = "N/A (No trips recorded)"

    maint_vehicles = [v.vehicle_id for v in vehicles.values() if v.odometer >= maint_threshold]

    avg_eff = (total_distance / total_fuel) if total_fuel > 0 else 0
    low_eff_vehicles = []
    for vid, fuel in fuel_by_vehicle.items():
        if fuel > 0:
            v_eff = dist_by_vehicle[vid] / fuel
            if v_eff < avg_eff:
                low_eff_vehicles.append(f"{vid} ({v_eff:.2f} km/unit)")

    with open(filename, mode="w") as file:
        file.write("=========================================\n")
        file.write("      ECOFLEET PERFORMANCE REPORT        \n")
        file.write("=========================================\n\n")
        file.write(f"Total Registered Vehicles       : {total_vehicles}\n")
        file.write(f"Total Delivery Trips Completed  : {total_trips}\n")
        file.write(f"Total Distance Travelled        : {total_distance:.2f} km\n")
        file.write(f"Total Fuel Consumed             : {total_fuel:.2f} units\n")
        file.write(f"Total Fuel Expenses             : Rs. {total_expense:.2f}\n")
        file.write(f"Highest Fuel Consumption Vehicle: {highest_fuel_str}\n\n")

        file.write("Vehicles Requiring Maintenance:\n")
        if maint_vehicles:
            for vid in maint_vehicles:
                file.write(f"  - {vid} (Odometer: {vehicles[vid].odometer} km)\n")
        else:
            file.write("  - None\n")

        file.write(f"\nVehicles Below Average Efficiency ({avg_eff:.2f} km/unit):\n")
        if low_eff_vehicles:
            for item in low_eff_vehicles:
                file.write(f"  - {item}\n")
        else:
            file.write("  - None\n")

    print(f"Report saved to {filename}!")
