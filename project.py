class Vehicle:
    def __init__(self, seating_capacity, fare, total_fare):
        self.seating_capacity = seating_capacity
        self.fare = fare
        self.total_fare = total_fare

    def fare_details(self):
        print(f"Car's seating capacity = {self.seating_capacity}, Car's fare = {self.fare}, Car's total fare = {self.total_fare}")


class Bus(Vehicle):
    def __init__(self, seating_capacity, maintainance, fare, total_fare):
        super().__init__(seating_capacity, fare, total_fare)
        self.maintainance = maintainance

    def payment(self):
        print(f"Bus seating capacity = {self.seating_capacity}, Bus maintainance = {self.maintainance}, Bus fare = {self.fare}, Total Bus fare = {self.total_fare}")


# Create proper objects
vehicle_obj = Vehicle(6, 600, 660)
bus_obj = Bus(50, 500, 5000, 5500)

# Call methods
vehicle_obj.fare_details()
bus_obj.payment()
