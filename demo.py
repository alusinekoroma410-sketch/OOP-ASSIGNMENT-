from operations import (
    books, members, genres,
    add_book, add_member, borrow_book, return_book,
    search_books, update_book, delete_book, delete_member
)

def print_state():
    print("=== BOOKS ===")
    for isbn, b in books.items():
        print(isbn, b)
    print("=== MEMBERS ===")
    for m in members:
        print(m)
    print()

def main():
    print("Genres available:", genres)
    # Add books
    print("Add book B1:", add_book("B1", "Python Basics", "John Doe", "Non-Fiction", 2))
    print("Add book B2:", add_book("B2", "Adventures", "Jane Q", "Fiction", 1))
    print("Add duplicate ISBN:", add_book("B1", "Should Fail", "X", "Fiction", 1))
    # Add members
    print("Add member M1:", add_member("M1", "Alice", "alice@example.com"))
    print("Add member M2:", add_member("M2", "Bob", "bob@example.com"))
    print_state()

    # Borrowing
    print("M1 borrow B1:", borrow_book("M1", "B1"))  # should succeed
    print("M1 borrow B1 again:", borrow_book("M1", "B1"))  # should succeed (2 copies existed)
    print("M1 borrow B1 third attempt (no copies):", borrow_book("M1", "B1"))  # should fail
    print_state()

    # Return
    print("M1 return B1:", return_book("M1", "B1"))
    print_state()

    # Deletion attempts
    print("Try delete B1 (should fail if borrowed remains):", delete_book("B1"))
    print("M1 returns remaining B1:", return_book("M1", "B1"))
    print("Now delete B1:", delete_book("B1"))
    print_state()

    # Search
    print("Search 'python':", search_books("python"))
    # Update book
    print("Update B2 total copies to 3:", update_book("B2", total_copies=3))
    print_state()

    # Clean up delete members
    print("Delete member M1 (should succeed):", delete_member("M1"))
    print("Delete member M2 (should succeed):", delete_member("M2"))
    print_state()

if __name__ == "__main__":
    main()
