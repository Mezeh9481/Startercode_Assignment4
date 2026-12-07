
# Movie Ticket Booking System

A Python-based movie ticket booking system developed for CSCN73010 Software Quality III - Assignment 4.

## Features

- Customer age validation (minimum age: 13).
- Ticket quantity validation.
- Available seat validation.
- Automatic seat count updates after successful bookings.
- Rejection of bookings for sold-out movies.
- Application Driver Layer for acceptance testing.
- Automated unit and acceptance tests.

## Project Structure

- `src/movie_booking/` - Core application and booking logic.
- `drivers/` - Application Driver compatibility interface.
- `tests/unit/` - Unit tests.
- `tests/acceptance/` - Acceptance tests and scenarios.
- `dist/` - Generated source distribution and wheel packages.

## Requirements

- Python 3.9 or newer.
- pip
- pytest (for running tests).
- build (for generating distributions).

## Run Tests

```powershell
python -m pytest -v
```

## Build Distributions

```powershell
python -m pip install build
python -m build
```

The generated `.tar.gz` and `.whl` files are placed in `dist/`.

## Install the Wheel

```powershell
python -m pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
```

## Application Driver Example

```python
from movie_booking.booking_driver import BookingDriver

driver = BookingDriver()
driver.create_movie("The Batman", 20)
driver.create_customer("John", 25)

result = driver.book_tickets(2)

print(result)
print(driver.get_available_seats())
```

## GitHub Repository

https://github.com/Mezeh9481/Startercode_Assignment4
