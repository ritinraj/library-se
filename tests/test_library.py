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
