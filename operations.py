
genres = ("Fiction", "Non-Fiction", "Sci-Fi", "Biography", "Children", "Reference")

books = {}  # ISBN -> book dict
members = []  # list of member dicts
def find_member_index(member_id):
    for idx, m in enumerate(members):
        if m["member_id"] == member_id:
            return idx
    return None


def is_valid_genre(genre):
    return genre in genres
def add_book(isbn, title, author, genre, total_copies=1):
    """
    Add a book if ISBN is unique and genre is valid.
    Returns: True if added, False otherwise.
    """
    if isbn in books:
        return False  # ISBN must be unique
    if not is_valid_genre(genre):
        return False
    if total_copies < 1:
        return False
    books[isbn] = {
        "title": title,
        "author": author,
        "genre": genre,
        "total_copies": int(total_copies),
        "available": int(total_copies),
    }
    return True


def add_member(member_id, name, email):
    """
    Add a member if ID is unique.
    Returns True if added, False otherwise.
    """
    if find_member_index(member_id) is not None:
        return False
    members.append({
        "member_id": member_id,
        "name": name,
        "email": email,
        "borrowed_books": []  # list of ISBNs
    })
    return True


def search_books(query):
    """
    Search books by title or author (case-insensitive substring match).
    Returns list of (isbn, book_dict) matches.
    """
    q = str(query).lower()
    results = []
    for isbn, info in books.items():
        if q in info["title"].lower() or q in info["author"].lower():
            results.append((isbn, info.copy()))
    return results


def update_book(isbn, **updates):
    """
    Update book details. Allowed updates: title, author, genre, total_copies.
    If changing total_copies, adjust available accordingly (preserve borrowed count).
    Returns True if updated, False if isbn not found or invalid genre or invalid total.
    """
    if isbn not in books:
        return False
    book = books[isbn]
    if "genre" in updates:
        if not is_valid_genre(updates["genre"]):
            return False
        book["genre"] = updates["genre"]
    if "title" in updates:
        book["title"] = updates["title"]
    if "author" in updates:
        book["author"] = updates["author"]
    if "total_copies" in updates:
        new_total = int(updates["total_copies"])
        if new_total < 0:
            return False
        borrowed = book["total_copies"] - book["available"]
        if new_total < borrowed:
            return False
        book["total_copies"] = new_total
        book["available"] = new_total - borrowed
    return True


def update_member(member_id, **updates):
    """
    Update member details: name, email.
    Returns True if updated, False if not found.
    """
    idx = find_member_index(member_id)
    if idx is None:
        return False
    member = members[idx]
    if "name" in updates:
        member["name"] = updates["name"]
    if "email" in updates:
        member["email"] = updates["email"]
    return True


def delete_book(isbn):
    """
    Delete book only if no borrowed copies exist.
    That means available == total_copies (no outstanding borrows).
    Returns True if deleted, False otherwise.
    """
    if isbn not in books:
        return False
    book = books[isbn]
    if book["available"] != book["total_copies"]:
        return False  # some copies are borrowed
    del books[isbn]
    return True


def delete_member(member_id):
    """
    Delete a member only if they have no borrowed books.
    Returns True if deleted, False otherwise.
    """
    idx = find_member_index(member_id)
    if idx is None:
        return False
    if members[idx]["borrowed_books"]:
        return False
    members.pop(idx)
    return True


def borrow_book(member_id, isbn):
    """
    Allow a member to borrow up to 3 books if available.
    Returns True if borrow successful, False otherwise.
    """
    idx = find_member_index(member_id)
    if idx is None:
        return False
    if isbn not in books:
        return False
    member = members[idx]
    book = books[isbn]
    if len(member["borrowed_books"]) >= 3:
        return False  # limit reached
    if book["available"] < 1:
        return False  # no available copies
    # borrow
    member["borrowed_books"].append(isbn)
    book["available"] -= 1
    return True


def return_book(member_id, isbn):
    """
    Return a borrowed book.
    Returns True if returned successfully, False otherwise.
    """
    idx = find_member_index(member_id)
    if idx is None:
        return False
    if isbn not in books:
        return False
    member = members[idx]
    if isbn not in member["borrowed_books"]:
        return False
    # return
    member["borrowed_books"].remove(isbn)
    books[isbn]["available"] += 1
    if books[isbn]["available"] > books[isbn]["total_copies"]:
        books[isbn]["available"] = books[isbn]["total_copies"]
    return True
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
