books =  {"To Kill a Mockingbird": "Harper Lee", "1984": "George Orwell", "Pride and Prejudice": "Jane Austen"}
books["The Great Gatsby"] = "F. Scott Fitzgerald"

books.pop("1984")
books = dict(sorted(books.items()))
print(len(books))


print(books)

print("first book:", list(books.keys())[0])
print("last book:", list(books.keys())[-1])
print("first author:", list(books.values())[0])

shelves = {"M1": ["To Kill a Mockingbird", "Pride and Prejudice"], "M2": [""]}
shelves = {"M3": ["The Great Gatsby", "1984"]}

print("shelf map:", shelves)

def where_is_book(book_title):
    for shelf, books in shelves.items():
        if book_title in books:
            return shelf
    return None

book_title = input("Enter a book title to find its shelf:")
shelf = where_is_book(book_title)
if shelf:
    print(f"The book '{book_title}' is on shelf {shelf}.")
else:
    print(f"The book '{book_title}' is not found in the library.")

librarian = {"name": "John Doe", "employee_id": 12345, "contact": "john.doe@library.com"}

print("Librarian Info:")
print("Name:", librarian["name"])
