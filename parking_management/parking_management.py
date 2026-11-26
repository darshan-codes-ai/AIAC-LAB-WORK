"""A simple parking charge calculator and vehicle record manager."""

import math
import sys


class ParkingVehicle:
    """Store a vehicle's parking details and calculate its parking charge."""

    def __init__(self, vehicle_number, vehicle_type, parking_hours):
        if not isinstance(vehicle_number, str) or not vehicle_number.strip():
            raise ValueError("Vehicle number cannot be empty.")
        if not isinstance(vehicle_type, str):
            raise ValueError("Vehicle type must be Bike, Car, or Bus.")
        if isinstance(parking_hours, bool) or not isinstance(
            parking_hours, (int, float)
        ):
            raise ValueError("Parking hours must be a positive number.")
        if not math.isfinite(parking_hours) or parking_hours <= 0:
            raise ValueError("Parking hours must be a finite positive number.")

        vehicle_types = {
            "bike": "Bike",
            "car": "Car",
            "bus": "Bus",
        }
        normalized_type = vehicle_types.get(vehicle_type.strip().lower())
        if normalized_type is None:
            raise ValueError("Vehicle type must be Bike, Car, or Bus.")

        self.vehicle_number = vehicle_number.strip()
        self.vehicle_type = normalized_type
        self.parking_hours = parking_hours

    def calculate_parking_charge(self):
        """Return the charge using the rate for this vehicle type."""
        if self.vehicle_type == "Bike":
            hourly_rate = 20
        elif self.vehicle_type == "Car":
            hourly_rate = 50
        else:
            hourly_rate = 100

        return hourly_rate * self.parking_hours


def add_vehicle(vehicles, vehicle_number, vehicle_type, parking_hours):
    """Validate and add a vehicle to the records list."""
    vehicle = ParkingVehicle(vehicle_number, vehicle_type, parking_hours)
    if any(
        existing.vehicle_number.casefold() == vehicle.vehicle_number.casefold()
        for existing in vehicles
    ):
        raise ValueError("A vehicle with this number is already recorded.")

    vehicles.append(vehicle)
    return vehicle


def display_vehicles(vehicles):
    """Print all vehicle records and their parking charges."""
    if not vehicles:
        print("No vehicles are recorded.")
        return

    print(f"{'Vehicle Number':<18} {'Type':<8} {'Hours':>8} {'Charge':>12}")
    print("-" * 50)
    for vehicle in vehicles:
        charge = vehicle.calculate_parking_charge()
        print(
            f"{vehicle.vehicle_number:<18} {vehicle.vehicle_type:<8} "
            f"{vehicle.parking_hours:>8g} ₹{charge:>10.2f}"
        )


def sort_by_parking_charges(vehicles):
    """Return records sorted from highest to lowest charge."""
    return sorted(
        vehicles,
        key=lambda vehicle: vehicle.calculate_parking_charge(),
        reverse=True,
    )


def search_vehicle(vehicles, vehicle_number):
    """Find a vehicle by number, ignoring letter case; return None if absent."""
    if not isinstance(vehicle_number, str):
        return None

    search_number = vehicle_number.strip().casefold()
    for vehicle in vehicles:
        if vehicle.vehicle_number.casefold() == search_number:
            return vehicle
    return None


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    vehicles = []
    add_vehicle(vehicles, "KA01AB1234", "Bike", 3)
    add_vehicle(vehicles, "KA02CD5678", "Car", 2)
    add_vehicle(vehicles, "KA03EF9012", "Bus", 1)

    print("All parking records:")
    display_vehicles(vehicles)

    print("\nRecords sorted by parking charge (highest first):")
    display_vehicles(sort_by_parking_charges(vehicles))

    vehicle_number = "KA02CD5678"
    found_vehicle = search_vehicle(vehicles, vehicle_number)
    print(f"\nSearch for {vehicle_number}:")
    if found_vehicle is None:
        print("Vehicle not found.")
    else:
        print(
            f"{found_vehicle.vehicle_number} is a {found_vehicle.vehicle_type}; "
            f"charge: ₹{found_vehicle.calculate_parking_charge():.2f}"
        )


if __name__ == "__main__":
    main()
