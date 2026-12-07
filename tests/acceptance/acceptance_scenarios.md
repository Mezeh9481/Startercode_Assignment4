
# Feature: Movie Ticket Booking

## Business Rule 1: Minimum Customer Age

### Scenario AT-01: Successful booking by an eligible customer

Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 2 tickets
Then the booking is successful
And 18 seats remain available

### Scenario AT-02: Customer meets minimum age requirement

Given a movie has 10 available seats
And a customer is exactly 13 years old
When the customer books 3 tickets
Then the booking is successful
And 7 seats remain available

### Scenario AT-03: Underage customer booking rejected

Given a movie has 20 available seats
And a customer is 12 years old
When the customer books 2 tickets
Then the booking is rejected
And 20 seats remain available

## Business Rule 2: Positive Ticket Quantity

### Scenario AT-04: Zero ticket quantity rejected

Given a movie has 20 available seats
And a customer is 25 years old
When the customer attempts to book 0 tickets
Then the booking is rejected
And 20 seats remain available

## Business Rule 3: Available Seat Capacity

### Scenario AT-05: Insufficient seats for booking

Given a movie has 5 available seats
And a customer is 25 years old
When the customer attempts to book 6 tickets
Then the booking is rejected
And 5 seats remain available

## Business Rule 4 and 5: Seat Reduction and Sold-Out Movies

### Scenario AT-06: Sold-out movie booking rejected

Given a movie has 0 available seats
And a customer is 25 years old
When the customer attempts to book 1 ticket
Then the booking is rejected
And the movie remains sold out
