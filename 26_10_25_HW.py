class Vehicle:
    def __init__(self, brand: str):
        self.brand = brand

    def show_info(self):
        print(f"Vehicle brand: {self.brand}")


class Car(Vehicle):
    def __init__(self, brand: str, fuel_type: str):
        Vehicle.__init__(self, brand)
        self.fuel_type = fuel_type

    def show_info(self):
        print(f"Car brand: {self.brand}")
        print(f"Fuel type: {self.fuel_type}")


class ElectricVehicle(Vehicle):
    def __init__(self, brand: str, battery_capacity: float):
        Vehicle.__init__(self, brand)
        self.battery_capacity = battery_capacity

    def show_info(self):
        print(f"Electric vehicle brand: {self.brand}")
        print(f"Battery capacity: {self.battery_capacity} kWh")


class HybridCar(Car, ElectricVehicle):
    def __init__(self, brand: str, fuel_type: str, battery_capacity: float, mode: str = "Hybrid"):
        Car.__init__(self, brand, fuel_type)
        ElectricVehicle.__init__(self, brand, battery_capacity)
        if mode not in ("Petrol", "Electric", "Hybrid"):
            raise ValueError("mode must be 'Petrol', 'Electric', or 'Hybrid'")
        self.mode = mode

    def show_info(self):
        print(f"Hybrid car brand: {self.brand}")
        print(f"Fuel type: {self.fuel_type}")
        print(f"Battery capacity: {self.battery_capacity} kWh")
        print(f"Current mode: {self.mode}")

    def switch_mode(self):
        print(f"Switching to {self.mode} mode...")


if __name__ == "__main__":
    c = Car("Toyota", "Petrol")
    ev = ElectricVehicle("Tesla", 75.0)
    hc = HybridCar("Toyota Prius", "Petrol", 8.8, mode="Hybrid")

    c.show_info()
    print("---")
    ev.show_info()
    print("---")
    hc.show_info()
    hc.switch_mode()

