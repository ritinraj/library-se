class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            raise ValueError("Book ID already exists")

        self.books[book_id] = {
            "title": title,
            "author": author,
            "borrowed": False
        }
    def borrow_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book does not exist")

        if self.books[book_id]["borrowed"]:
            raise ValueError("Book already borrowed")

        self.books[book_id]["borrowed"] = True

    def return_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book does not exist")

        self.books[book_id]["borrowed"] = False
    
    def generate_report(self):
        report = []
        report.append("Book ID | Title | Author | Status")

        for book_id, info in self.books.items():
            status = "Borrowed" if info["borrowed"] else "Available"
            report.append(f"{book_id} | {info['title']} | {info['author']} | {status}")

        return report
