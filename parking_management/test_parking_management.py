import unittest

from parking_management import (
    ParkingVehicle,
    add_vehicle,
    search_vehicle,
    sort_by_parking_charges,
)


class ParkingManagementTests(unittest.TestCase):
    def test_calculates_charge_for_each_vehicle_type(self):
        self.assertEqual(ParkingVehicle("B1", "Bike", 2).calculate_parking_charge(), 40)
        self.assertEqual(ParkingVehicle("C1", "Car", 2).calculate_parking_charge(), 100)
        self.assertEqual(ParkingVehicle("B2", "Bus", 2).calculate_parking_charge(), 200)

    def test_rejects_invalid_parking_hours(self):
        for hours in (0, -1, "two", True, float("nan"), float("inf")):
            with self.subTest(hours=hours):
                with self.assertRaises(ValueError):
                    ParkingVehicle("A1", "Car", hours)

    def test_rejects_invalid_vehicle_type(self):
        for vehicle_type in ("Truck", "", None):
            with self.subTest(vehicle_type=vehicle_type):
                with self.assertRaises(ValueError):
                    ParkingVehicle("A1", vehicle_type, 1)

    def test_search_returns_none_for_missing_vehicle(self):
        vehicles = [ParkingVehicle("A1", "Bike", 1)]
        self.assertIsNone(search_vehicle(vehicles, "missing"))

    def test_search_ignores_vehicle_number_letter_case(self):
        vehicles = [ParkingVehicle("KA01AB1234", "Bike", 1)]
        self.assertEqual(search_vehicle(vehicles, "ka01ab1234"), vehicles[0])

    def test_sort_orders_vehicles_by_highest_charge_first(self):
        vehicles = [
            ParkingVehicle("B1", "Bike", 1),
            ParkingVehicle("C1", "Car", 2),
            ParkingVehicle("B2", "Bus", 2),
        ]
        ordered = sort_by_parking_charges(vehicles)
        self.assertEqual([vehicle.vehicle_number for vehicle in ordered], ["B2", "C1", "B1"])

    def test_add_vehicle_rejects_duplicate_number(self):
        vehicles = []
        add_vehicle(vehicles, "A1", "Bike", 1)
        with self.assertRaises(ValueError):
            add_vehicle(vehicles, "a1", "Car", 1)


if __name__ == "__main__":
    unittest.main()
