import unittest
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):

    def test_add_book_success(self):
        lib = Library()
        lib.add_book(1, "1984", "George Orwell")
        self.assertIn(1, lib.books)

    def test_add_duplicate_book(self):
        lib = Library()
        lib.add_book(1, "1984", "George Orwell")

        with self.assertRaises(ValueError):
            lib.add_book(1, "Animal Farm", "George Orwell")

if __name__ == "__main__":
    unittest.main()
    def test_borrow_book_success(self):
        lib = Library()
        lib.add_book(1, "1984", "George Orwell")
        lib.borrow_book(1)
        self.assertTrue(lib.books[1]["borrowed"])

    def test_borrow_already_borrowed_book(self):
        lib = Library()
        lib.add_book(1, "1984", "George Orwell")
        lib.borrow_book(1)

        with self.assertRaises(ValueError):
            lib.borrow_book(1)

    def test_return_book(self):
        lib = Library()
        lib.add_book(1, "1984", "George Orwell")
        lib.borrow_book(1)
        lib.return_book(1)
        self.assertFalse(lib.books[1]["borrowed"])
    def test_report_contains_header(self):
        lib = Library()
        report = lib.generate_report()
        self.assertIn("Book ID", report[0])

    def test_report_contains_book(self):
        lib = Library()
        lib.add_book(1, "1984", "George Orwell")
        report = lib.generate_report()
        self.assertTrue(len(report) > 1)
