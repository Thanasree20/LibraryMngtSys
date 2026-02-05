class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book_id, book_name):
        self.books[book_id] = book_name
        print(f"Book '{book_name}' added successfully.")

    def remove_book(self, book_id):
        if book_id in self.books:
            removed = self.books.pop(book_id)
            print(f"Book '{removed}' removed.")
        else:
            print("Book not found.")

    def display_books(self):
        if not self.books:
            print("No books available.")
        else:
            print("Available Books:")
            for bid, name in self.books.items():
                print(f"{bid} : {name}")
