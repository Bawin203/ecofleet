class Vehicle:
    def __init__(self, vehicle_id, reg_no, v_type, fuel_type, capacity, odometer, status):
        self.vehicle_id = vehicle_id
        self.reg_no = reg_no
        self.v_type = v_type
        self.fuel_type = fuel_type
        self.capacity = capacity
        self.odometer = odometer
        self.status = status

class Trip:
    def __init__(self, trip_id, vehicle_id, driver_name, source, destination, distance, fuel_consumed, fuel_cost, trip_date):
        self.trip_id = trip_id
        self.vehicle_id = vehicle_id
        self.driver_name = driver_name
        self.source = source
        self.destination = destination
        self.distance = distance
        self.fuel_consumed = fuel_consumed
        self.fuel_cost = fuel_cost
        self.trip_date = trip_date

def vehicle_menu(vehicles, trips):
    print("\n[Member 1's Vehicle Menu will go here]")
