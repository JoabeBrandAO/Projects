import matplotlib.pyplot as plt

class Book:
    """
    Represents a book in the library with title, author, genre, and quantity.
    """
    def __init__(self, title, author, genre, quantity):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Book title cannot be empty.")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Book author cannot be empty.")
        if not isinstance(genre, str) or not genre.strip():
            raise ValueError("Book genre cannot be empty.")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Book quantity must be a non-negative integer.")

        self.title = title.strip()
        self.author = author.strip()
        self.genre = genre.strip()
        self.quantity = quantity

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, Genre: {self.genre}, Quantity: {self.quantity}"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', '{self.genre}', {self.quantity})"

library = []

def add_book(title, author, genre, quantity):
    """
    Adds a new book to the library. If the book already exists,
    it updates its quantity.
    """
    try:
        # Check if the book already exists
        for existing_book in library:
            if existing_book.title.lower() == title.lower() and \
               existing_book.author.lower() == author.lower() and \
               existing_book.genre.lower() == genre.lower():
                existing_book.quantity += quantity
                print(f"Quantity for book '{title}' updated to {existing_book.quantity}.")
                return

        new_book = Book(title, author, genre, quantity)
        library.append(new_book)
        print(f"Book '{title}' added successfully!")
    except ValueError as e:
        print(f"Error adding book: {e}")

def list_books():
    """
    Lists all books currently in the library.
    """
    if not library:
        print("No books registered in the library.")
        return
    print("\n--- Books in Library ---")
    for book in library:
        print(book)
    print("------------------------")

def search_book(term):
    """
    Searches for books by title, author, or genre (case-insensitive).
    """
    found_books = []
    term_lower = term.lower()
    for book in library:
        if term_lower in book.title.lower() or \
           term_lower in book.author.lower() or \
           term_lower in book.genre.lower():
            found_books.append(book)

    if not found_books:
        print(f"No books found matching '{term}'.")
        return

    print(f"\n--- Books found for '{term}' ---")
    for book in found_books:
        print(book)
    print("-----------------------------------")

def remove_book(title):
    """
    Removes a book from the library by its title.
    """
    global library
    remaining_books = [book for book in library if book.title.lower() != title.lower()]
    if len(remaining_books) < len(library):
        library = remaining_books
        print(f"Book '{title}' removed successfully!")
    else:
        print(f"Book '{title}' not found in the library.")

def update_book_quantity(title, new_quantity):
    """
    Updates the quantity of an existing book.
    """
    try:
        if not isinstance(new_quantity, int) or new_quantity < 0:
            raise ValueError("The new quantity must be a non-negative integer.")

        for book in library:
            if book.title.lower() == title.lower():
                book.quantity = new_quantity
                print(f"Quantity for book '{title}' updated to {new_quantity}.")
                return
        print(f"Book '{title}' not found for update.")
    except ValueError as e:
        print(f"Error updating quantity: {e}")

def generate_genre_chart():
    """
    Generates and displays a chart of the total quantity of books per genre.
    """
    if not library:
        print("No books registered to generate the chart.")
        return

    genres = {}
    for book in library:
        genres[book.genre] = genres.get(book.genre, 0) + book.quantity

    if not genres:
        print("No genre data to generate the chart.")
        return

    genre_names = list(genres.keys())
    quantity_by_genre = list(genres.values())

    plt.figure(figsize=(10, 6)) # Set figure size
    plt.plot(genre_names, quantity_by_genre, marker='o', linestyle='-', color='skyblue')
    plt.title('Total Quantity of Books by Genre', fontsize=16)
    plt.xlabel('Genre', fontsize=12)
    plt.ylabel('Quantity of Books', fontsize=12)
    plt.xticks(rotation=45, ha='right') # Rotate X-axis labels
    plt.yticks(range(0, max(quantity_by_genre) + 2, 2)) # Adjust Y-axis ticks
    plt.grid(True, linestyle='--', alpha=0.7)

    for i, genre in enumerate(genre_names):
        plt.text(i, quantity_by_genre[i], str(quantity_by_genre[i]), ha='center', va='bottom', fontsize=10, color='darkgreen')

    plt.tight_layout() # Adjust layout to prevent overlap
    plt.show()

def menu():
    """
    Displays the interactive library menu.
    """
    while True:
        print("\n--- Library Menu ---")
        print("1. Add Book")
        print("2. List Books")
        print("3. Search Book")
        print("4. Remove Book")
        print("5. Update Book Quantity")
        print("6. Generate Genre Chart")
        print("7. Exit")
        print("--------------------")

        choice = input("Choose an option: ")

        if choice == '1':
            title = input("Book Title: ")
            author = input("Book Author: ")
            genre = input("Book Genre: ")
            try:
                quantity = int(input("Quantity: "))
                add_book(title, author, genre, quantity)
            except ValueError:
                print("Invalid quantity. Please enter an integer.")
        elif choice == '2':
            list_books()
        elif choice == '3':
            term = input("Enter title, author, or genre to search: ")
            search_book(term)
        elif choice == '4':
            title = input("Title of the book to remove: ")
            remove_book(title)
        elif choice == '5':
            title = input("Title of the book to update quantity: ")
            try:
                new_quantity = int(input("New quantity: "))
                update_book_quantity(title, new_quantity)
            except ValueError:
                print("Invalid quantity. Please enter an integer.")
        elif choice == '6':
            generate_genre_chart()
        elif choice == '7':
            print("Exiting library. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

# Initial data
add_book("1984", "George Orwell", "Science Fiction", 5)
add_book("The Lord of the Rings", "J.R.R. Tolkien", "Fantasy", 3)
add_book("Animal Farm", "George Orwell", "Fiction", 4)
add_book("The Hobbit", "J.R.R. Tolkien", "Fantasy", 2)
add_book("Fahrenheit 451", "Ray Bradbury", "Science Fiction", 6)

# Start the interactive menu
if __name__ == "__main__":
    menu()