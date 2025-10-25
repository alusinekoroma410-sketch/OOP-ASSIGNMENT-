from operations import (
    books, members, genres,
    add_book, add_member, borrow_book, return_book,
    search_books, update_book, delete_book, delete_member
)


books.clear()
members.clear()

# Test 1: Add valid book and reject duplicate ISBN & invalid genre
assert add_book("T1", "Test Title", "Auth", "Fiction", 2) is True
assert add_book("T1", "Other", "X", "Fiction", 1) is False  # duplicate ISBN
assert add_book("T2", "Other", "X", "BadGenre", 1) is False  # invalid genre

# Test 2: Add members and prevent duplicate member id
assert add_member("U1", "User One", "u1@example.com") is True
assert add_member("U1", "User One Dup", "u1@example.com") is False

# Test 3: Borrowing reduces availability and enforces limit
assert borrow_book("U1", "T1") is True  # available goes from 2 -> 1
assert borrow_book("U1", "T1") is True  # available goes from 1 -> 0
# Borrowing unavailable copy should fail
assert borrow_book("U1", "T1") is False

# Test 4: Borrow limit of 3 enforced
add_book("B100", "B100title", "A", "Fiction", 1)
add_book("B101", "B101title", "A", "Fiction", 1)
add_book("B102", "B102title", "A", "Fiction", 1)
# Member U2
assert add_member("U2", "User Two", "u2@example.com") is True
assert borrow_book("U2", "B100") is True
assert borrow_book("U2", "B101") is True
assert borrow_book("U2", "B102") is True
# 4th borrow attempt should fail
add_book("B103", "B103title", "A", "Fiction", 1)
assert borrow_book("U2", "B103") is False

# Test 5: Return book updates availability; delete member only when no borrowed books
assert return_book("U2", "B100") is True
# Now U2 still has 2 borrowed books, delete should fail
assert delete_member("U2") is False
# Return remaining
assert return_book("U2", "B101") is True
assert return_book("U2", "B102") is True
# Now can delete
assert delete_member("U2") is True

# Test 6: Update book total copies cannot be set below currently borrowed
# Setup: T3 with 3 copies, borrow 2 -> 1 available
add_book("T3", "Title3", "A", "Fiction", 3)
add_member("U3", "User3", "u3@example.com")
add_member("U4", "User4", "u4@example.com")
assert borrow_book("U3", "T3") is True
assert borrow_book("U4", "T3") is True
# Attempt to reduce total to 1 (less than 2 borrowed) should fail
assert update_book("T3", total_copies=1) is False
# Valid update
assert update_book("T3", total_copies=4) is True

print("All tests passed.")
