books =  {"To Kill a Mockingbird": "Harper Lee", "1984": "George Orwell", "Pride and Prejudice": "Jane Austen"}
books["The Great Gatsby"] = "F. Scott Fitzgerald"
print("THESE ARE THE BOOKS IN THE LIBRARY:")
print(books)

librarian = {"name": "John Doe", "employee_id": 12345, "contact": "john.doe@library.com"}
print("Librarian Info:")
print("Name:", librarian["name"])
print("Employee ID:", librarian["employee_id"])
shelves = {
    "M1": ["To Kill a Mockingbird", "Pride and Prejudice"],
    "M2": ["1984"],
    "M3": ["The Great Gatsby" ],
    "M4": []
}

book_title = input("ENTER A BOOK TITLE TO FIND ITS SHELF: ")

found = False

for shelf, books in shelves.items():
    if book_title in books:
        print(f"The book '{book_title}' is on shelf {shelf}.")
        found = True

if not found:
    print(f"The book '{book_title}' is not found in the library.")


