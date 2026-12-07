
# Feature: Movie Ticket Booking

## Minimum age

### AT-01: An eligible customer books tickets

Given 20 seats are available
And the customer is 25
When the customer books 2 tickets
Then the booking succeeds
And 18 seats are available

### AT-02: A 13-year-old meets the minimum age

Given 10 seats are available
And the customer is 13
When the customer books 3 tickets
Then the booking succeeds
And 7 seats are available

### AT-03: An underage customer cannot book

Given 20 seats are available
And the customer is 12
When the customer books 2 tickets
Then the booking is rejected
And 20 seats are available

## Ticket quantity

### AT-04: Zero tickets cannot be booked

Given 20 seats are available
And the customer is 25
When the customer tries to book 0 tickets
Then the booking is rejected
And 20 seats are available

## Seat availability

### AT-05: A booking cannot exceed available seats

Given 5 seats are available
And the customer is 25
When the customer tries to book 6 tickets
Then the booking is rejected
And 5 seats are available

## Sold-out movies

### AT-06: A sold-out movie cannot be booked

Given the movie is sold out
And the customer is 25
When the customer tries to book 1 ticket
Then the booking is rejected
And the movie remains sold out
