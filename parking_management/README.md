# Parking Management System

A beginner-friendly Python example that records parked vehicles and calculates charges:

- Bike: ₹20 per hour
- Car: ₹50 per hour
- Bus: ₹100 per hour

Vehicle types are accepted regardless of letter case. Parking hours must be a positive number, and each vehicle number can be recorded only once.

## Run the program

Open a terminal in this folder and run:

```bash
python parking_management.py
```

The program creates three example records, displays them, sorts them by charge from highest to lowest, and searches for a vehicle by number. Reusable functions are provided for adding, displaying, sorting, and searching records.

## Run the tests

```bash
python -m unittest -v
```

The tests cover charge calculation, invalid hours, unsupported vehicle types, missing vehicle searches, sorting, and duplicate vehicle numbers.

## Sample output

```text
All parking records:
Vehicle Number     Type        Hours       Charge
--------------------------------------------------
KA01AB1234         Bike            3 ₹     60.00
KA02CD5678         Car             2 ₹    100.00
KA03EF9012         Bus             1 ₹    100.00

Records sorted by parking charge (highest first):
Vehicle Number     Type        Hours       Charge
--------------------------------------------------
KA02CD5678         Car             2 ₹    100.00
KA03EF9012         Bus             1 ₹    100.00
KA01AB1234         Bike            3 ₹     60.00

Search for KA02CD5678:
KA02CD5678 is a Car; charge: ₹100.00
```
