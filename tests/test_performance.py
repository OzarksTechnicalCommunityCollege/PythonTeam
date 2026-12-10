from library_app.book import Book
from library_app.catalog import Catalog
from library_app.reservation import Reservation



def test_checkout_performance(benchmark):
    """Benchmark: a single checkout on a freshly created book."""

    def setup():
        book = Book("Performance Test", "Author", "PERF-001", 1)
        return (book,), {}

    def checkout(book):
        book.check_out()

    benchmark.pedantic(checkout, setup=setup, rounds=1_000)


def test_catalog_search_performance(benchmark):
    """Benchmark: search across a catalog of 1,000 books."""
    catalog = Catalog()
    for i in range(1_000):
        catalog.add_book(Book(f"Book {i}", "Author", f"ISBN-{i:04d}", 3))

    def search_loop():
        catalog.search_by_title("Book 5")

    benchmark(search_loop)


def test_reservation_creation_performance(benchmark):
    """Benchmark: create 1,000 reservations."""

    def create_loop():
        for i in range(1_000):
            Reservation(f"ISBN-{i:04d}", "Test Customer")

    benchmark(create_loop)