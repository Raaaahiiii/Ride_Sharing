# Ride Sharing System

A simple object-oriented **Ride Sharing System** built in Python. It models a ride-sharing company with riders, drivers, and vehicles — simulating ride requests, driver matching, fare calculation, and wallet transactions.

## Features

- Register riders and drivers under a ride-sharing company
- Riders can request a ride to a destination with a chosen vehicle type (car/bike)
- Automatic driver matching from available drivers
- Fare calculation based on distance and vehicle type
- Ride lifecycle handling: start ride → reach destination → end ride
- Wallet system: fare is automatically deducted from the rider and credited to the driver
- Printable ride summary (driver, vehicle, locations, total cost)

## Project Structure

| File | Description |
|---|---|
| `main.py` | Entry point — sets up the company, a rider, and a driver, then simulates a full ride |
| `ride.py` | `RideSharing`, `Ride`, `RideRequest`, and `RideMatching` classes — core ride logic, fare calculation, and driver matching |
| `users.py` | `User` (abstract base), `Rider`, and `Driver` classes — profiles, wallet, ride requests, and ride completion |
| `vehicle.py` | `Vehicle` (abstract base), `Car`, and `Bike` classes — vehicle types and their rates |

## How to Run

Make sure you have Python 3 installed, then from the project folder run:

```bash
python main.py
```

## Sample Output

```
Looking for Driver....
Ride Details: 
Rider: Rahim Uddin
Driver: Karim Uddin
Selected Car: car
Start Location: Magura
End Location: Uttara
Total Cost: 300
Rahim's wallet: 900
Karim's wallet: 300
```

## Concepts Demonstrated

- **Object-Oriented Programming (OOP)**: classes and relationships between them (RideSharing → Rider/Driver → Ride → Vehicle)
- **Abstraction**: `User` and `Vehicle` are abstract base classes (using `ABC` and `@abstractmethod`)
- **Inheritance**: `Rider` and `Driver` inherit from `User`; `Car` and `Bike` inherit from `Vehicle`
- **Encapsulation**: wallet balance and ride state are managed internally by each class
- **Composition**: a `Ride` object connects a rider, driver, and vehicle together

## Author

Built as a learning project to practice Python OOP concepts.
