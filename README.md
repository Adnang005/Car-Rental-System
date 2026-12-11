# Car-Rental-System

A simple command-line car rental application written in Python. Users can browse available cars, view specifications and pricing, accept the rental agreement, calculate their total cost, and handle car returns with late-fee calculation.

## Features

- Choose from 5 cars, each with horsepower, fuel type, seating capacity and pricing
- Car model-year check (2010 and above)
- Terms and conditions agreement before renting
- Total cost calculation based on rental days and hours
- 60% advance payment with the remaining 40% due on return
- Late-return charges:
  - 40-minute grace period
  - 10% extra charge per late hour
  - 50% extra charge per late day

## Available Cars

| # | Car             | Rent / Day (PKR) | Rent / Hour (PKR) | Seats |
|---|-----------------|------------------|-------------------|-------|
| 1 | Toyota Corolla  | 5,000            | 400               | 5     |
| 2 | Suzuki Mehran   | 2,500            | 300               | 5     |
| 3 | Honda Civic     | 10,000           | 700               | 5     |
| 4 | Land Cruiser    | 45,000           | 2,500             | 7     |
| 5 | Suzuki Cultus   | 5,000            | 400               | 5     |

## Requirements

- Python 3.8 or higher
- No external libraries needed

## How to Run

```bash
git clone https://github.com/<your-username>/car-rental-system.git
cd car-rental-system
python car_rental.py
```

## Usage

When the program starts you will see the main menu:

```
**** Welcome to Car Rental System ****
1. Select Car
2. Return Car
3. Exit Program....
```

1. **Select Car**: pick a car and model year, accept the agreement, enter rental duration, personal and payment details, and rental dates.
2. **Return Car**: report whether the car was returned late and see the final amount due.
3. **Exit**: close the program.

## Pricing Logic

```
Total = (days × daily rate) + (hours × hourly rate)
Advance payment = 60% of total
Remaining balance = 40% of total
Late day rate = daily rate + 50%
Late hour rate = hourly rate + 10%
```

## Known Limitations

- Rental data is not saved after the program closes
- Late time is entered manually instead of being calculated from dates
- Limited input validation
- Payment is simulated; no real transactions take place

## Future Improvements

- [ ] Validate all user input
- [ ] Calculate late fees automatically using `datetime`
- [ ] Store rentals in a JSON file or database
- [ ] Refactor car data into a dictionary
- [ ] Add unit tests
- [ ] Add a receipt printout

## Disclaimer

This is an educational project. Do not enter real account numbers or personal information.

## License

This project is licensed under the MIT License.

## Author

Your Name: [GitHub profile link]
