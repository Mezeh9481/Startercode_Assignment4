
from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    #Application Driver Layer for movie ticket booking acceptance tests.

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    def create_movie(self, title, seats):
        #Create a movie with the specified available seats.
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        #Create a customer with the specified age.
        self.customer = Customer(name, age)

    def book_tickets(self, count):
        #Submit a booking request through the booking system.
        self.result = self.system.book_ticket(
            self.customer,
            self.movie,
            count
        )
        return self.result

    def booking_was_successful(self):
        #Check whether the most recent booking succeeded.
        return self.result is not None and self.result["success"]

    def get_booking_result(self):
        #Return the result of the most recent booking.
        return self.result

    def get_available_seats(self):
        #Return the movie's current available seat count.
        return self.movie.available_seats
