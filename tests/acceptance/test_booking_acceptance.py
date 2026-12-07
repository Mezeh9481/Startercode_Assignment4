import pytest

from drivers.booking_driver import BookingDriver


@pytest.fixture
def driver():
    """Create a fresh booking driver for each acceptance scenario."""
    return BookingDriver()


def test_successful_booking(driver):
    """
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available
    """
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    result = driver.book_tickets(2)

    assert driver.booking_was_successful() is True
    assert result["message"] == "Booking successful"
    assert driver.get_available_seats() == 18


def test_successful_booking_at_minimum_age(driver):
    """
    Given a movie has 10 available seats
    And a customer is exactly 13 years old
    When the customer books 3 tickets
    Then the booking is successful
    And 7 seats remain available
    """
    driver.create_movie("Inception", 10)
    driver.create_customer("Alex", 13)

    result = driver.book_tickets(3)

    assert driver.booking_was_successful() is True
    assert result["message"] == "Booking successful"
    assert driver.get_available_seats() == 7


def test_underage_customer_booking_rejected(driver):
    """
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 2 tickets
    Then the booking is rejected
    And the available seats remain unchanged
    """
    driver.create_movie("The Batman", 20)
    driver.create_customer("Tim", 12)

    result = driver.book_tickets(2)

    assert driver.booking_was_successful() is False
    assert result["message"] == "Customer does not meet age requirement"
    assert driver.get_available_seats() == 20


def test_zero_ticket_quantity_rejected(driver):
    """
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer attempts to book 0 tickets
    Then the booking is rejected
    And the available seats remain unchanged
    """
    driver.create_movie("Interstellar", 20)
    driver.create_customer("John", 25)

    result = driver.book_tickets(0)

    assert driver.booking_was_successful() is False
    assert result["message"] == "Invalid ticket quantity"
    assert driver.get_available_seats() == 20


def test_insufficient_seats_booking_rejected(driver):
    """
    Given a movie has 5 available seats
    And a customer is 25 years old
    When the customer attempts to book 6 tickets
    Then the booking is rejected
    And 5 seats remain available
    """
    driver.create_movie("Dune", 5)
    driver.create_customer("Sarah", 25)

    result = driver.book_tickets(6)

    assert driver.booking_was_successful() is False
    assert result["message"] == "Not enough seats available"
    assert driver.get_available_seats() == 5


def test_sold_out_movie_booking_rejected(driver):
    """
    Given a movie has 0 available seats
    And a customer is 25 years old
    When the customer attempts to book 1 ticket
    Then the booking is rejected
    And the movie remains sold out
    """
    driver.create_movie("Oppenheimer", 0)
    driver.create_customer("David", 25)

    result = driver.book_tickets(1)

    assert driver.booking_was_successful() is False
    assert result["message"] == "Movie sold out"
    assert driver.get_available_seats() == 0
