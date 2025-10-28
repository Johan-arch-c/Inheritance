class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        return self.capacity\

class Bus(Vehicle):
    def fare(self):
        base_fare = super().fare()
        total_fare = base_fare + (0.10 * base_fare)
        return total_fare
if __name__ == "__main__":
    school_bus = Bus("School Volvo", 12, 50)
    print(f"Vehicle Name: {school_bus.name}")
    print(f"Total Bus Fare: {school_bus.fare()}")
