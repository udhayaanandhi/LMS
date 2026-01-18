class Library:
    def __init__(self):
        self.books = {}   # book_id : [book_name, author, quantity]

    def add_book(self, book_id, book_name, author, quantity):
        if book_id in self.books:
            self.books[book_id][2] += quantity
            print("Book quantity updated successfully.")
        else:
            self.books[book_id] = [book_name, author, quantity]
            print("Book added successfully.")

    def display_books(self):
        if not self.books:
            print("No books available in the library.")
            return
        print("\nAvailable Books:")
        print("ID\tName\t\tAuthor\t\tQuantity")
        for book_id, details in self.books.items():
            print(f"{book_id}\t{details[0]}\t{details[1]}\t{details[2]}")

    def issue_book(self, book_id):
        if book_id in self.books and self.books[book_id][2] > 0:
            self.books[book_id][2] -= 1
            print("Book issued successfully.")
        else:
            print("Book not available.")

    def return_book(self, book_id):
        if book_id in self.books:
            self.books[book_id][2] += 1
            print("Book returned successfully.")
        else:
            print("Invalid Book ID.")


# 🔐 Login Feature (NEW)
def login():
    print("Welcome to LMS - LOGIN FEATURE")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin" and password == "admin123":
        print("Login successful!")
        return True
    else:
        print("Invalid credentials!")
        return False


def main():
    if not login():
        return

    library = Library()
    while True:
        print("Welcome to LMS - MAIN BRANCH")
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. Display Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            name = input("Enter Book Name: ")
            author = input("Enter Author Name: ")
            quantity = int(input("Enter Quantity: "))
            library.add_book(book_id, name, author, quantity)

        elif choice == "2":
            library.display_books()

        elif choice == "3":
            book_id = input("Enter Book ID to issue: ")
            library.issue_book(book_id)

        elif choice == "4":
            book_id = input("Enter Book ID to return: ")
            library.return_book(book_id)

        elif choice == "5":
            print("Exiting Library Management System.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
