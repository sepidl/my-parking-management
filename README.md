# Parking Management System

A beginner-friendly, command-line parking management application written in Python. It allows a parking operator to register cars, process exits, calculate parking fees, and view the cars currently inside the parking lot.

## Features

- Register a car using its license plate.
- Prevent duplicate registration of a car that is already parked.
- Record the car's entry time.
- Process a car's exit and calculate the parking fee.
- Display all cars currently in the parking lot.
- Show a menu until the user chooses to exit.

## Requirements

- Python 3
- No external Python packages are required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sepidl/my-parking-management.git
cd my-parking-management
```

### 2. Run the program

On Windows:

```bash
py parking.py
```

On macOS or Linux:

```bash
python3 parking.py
```

## How to Use

Choose an option from the menu:

1. **Register car** — enter a license plate and its entry time.
2. **Exit car** — enter the license plate and exit time to calculate the fee.
3. **Show cars** — list all cars currently parked.
4. **Exit program** — close the application.

## Parking Fee

The current hourly fee is set to **2,000 Toman** in the `price` variable in `parking.py`. You can change this value to adjust the fee.

The program currently uses whole-number hours and calculates the fee as:

```text
Parking fee = Parking duration (hours) × Hourly price
```

## Project Structure

```text
my-parking-management/
└── parking.py
```

## Contributing

Suggestions and bug reports are welcome! Please open an [Issue](https://github.com/sepidl/my-parking-management/issues) to report a problem or suggest an improvement. You can also submit a Pull Request with a proposed change.

## License

No license has been specified for this project yet. All rights are reserved by the repository owner unless a license is added.
