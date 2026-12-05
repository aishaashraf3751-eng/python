books =  {"To Kill a Mockingbird": "Harper Lee", "1984": "George Orwell", "Pride and Prejudice": "Jane Austen"}
books["The Great Gatsby"] = "F. Scott Fitzgerald"
print(books)

librarian = {"name": "John Doe", "employee_id": 12345, "contact": "john.doe@library.com"}

print("Librarian Info:")
print("Name:", librarian["name"])
shelves = {"M1": ["To Kill a Mockingbird", "Pride and Prejudice"], "M2": ["1984"]}
shelves = {"M3": ["The Great Gatsby", "1984"]}
print("shelf map:", shelves)



 

book_title = input("Enter a book title to find its shelf:")
shelf = where_is_book(book_title)
if shelf:
    print(f"The book '{book_title}' is on shelf {shelves[shelf]}.")
else:
    print(f"The book '{book_title}' is not found in the library.")

