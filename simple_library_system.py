class Book:
    """
    Represents a single book in the library.
    """
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.is_checked_out = False
        self.checked_out_by = None 

    def __str__(self):
        status = "Checked Out" if self.is_checked_out else "Available"
        return f"| ISBN: {self.isbn.ljust(13)} | Title: {self.title.ljust(25)} | Author: {self.author.ljust(20)} | Status: {status}"

class Member:
    """
    Represents a single library member.
    """
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def __str__(self):
        return f"| ID: {self.member_id.ljust(10)} | Name: {self.name.ljust(20)} | Books Borrowed: {len(self.borrowed_books)}"


class Library:
    """
    The main Library Management System.
    This class orchestrates all the data and logic.
    """
    def __init__(self):
        self.books = {}
        
        self.members = {}

    def add_book(self, isbn, title, author):
        """Adds a new book to the library."""
        if isbn in self.books:
            print(f"\n[Error] Book with ISBN {isbn} already exists.")
            return
            
        book = Book(isbn, title, author)

        self.books[isbn] = book
        print(f"\n[Success] Book added: {book.title}")

    def add_member(self, member_id, name):
        """Registers a new member in the system."""
        if member_id in self.members:
            print(f"\n[Error] Member with ID {member_id} already exists.")
            return
            
        member = Member(member_id, name)

        self.members[member_id] = member
        print(f"\n[Success] Member added: {member.name}")

    def check_out_book(self, member_id, isbn):
        """Checks out a book to a member."""
        
        if member_id not in self.members:
            print(f"\n[Error] Member {member_id} not found.")
            return
            
        if isbn not in self.books:
            print(f"\n[Error] Book {isbn} not found.")
            return
            
        book = self.books[isbn]
        member = self.members[member_id]
        
        if book.is_checked_out:
            print(f"\n[Error] '{book.title}' is already checked out by member {book.checked_out_by}.")
            return
            
        book.is_checked_out = True
        book.checked_out_by = member_id
        member.borrowed_books.append(isbn)
        
        print(f"\n[Success] '{book.title}' checked out to {member.name}.")

    def return_book(self, member_id, isbn):
        """Returns a book from a member."""
        
        if member_id not in self.members:
            print(f"\n[Error] Member {member_id} not found.")
            return
            
        if isbn not in self.books:
            print(f"\n[Error] Book {isbn} not found.")
            return
            
        book = self.books[isbn]
        member = self.members[member_id]
        
        if not book.is_checked_out or book.checked_out_by != member_id:
            print(f"\n[Error] '{book.title}' was not checked out by {member.name}.")
            return
            
        if isbn not in member.borrowed_books:
            print(f"[Error] Internal state mismatch: Member {member_id} does not have {isbn} in their list.")
            return

        book.is_checked_out = False
        book.checked_out_by = None
        member.borrowed_books.remove(isbn)
        
        print(f"\n[Success] '{book.title}' returned by {member.name}.")

    def search_book_by_title(self, title_prefix):
        """
        Searches for books based on a title prefix.
        
        DSA: Linear Search Algorithm (O(n))
        This is a simple but less efficient search. It must check every
        book in the library.
        """
        print(f"\n--- Searching for books starting with '{title_prefix}' ---")
        
        found_books = []
        search_lower = title_prefix.lower()

        for book in self.books.values():
            if book.title.lower().startswith(search_lower):
                found_books.append(book)
        
        if not found_books:
            print("No books found.")
            return

        for book in found_books:
            print(book)
        print("--------------------------------------------------")

    def view_all_books(self):
        """Displays a list of all books in the library."""
        print("\n--- All Books in Library ---")
        if not self.books:
            print("No books in library.")
            return
            
        for book in self.books.values():
            print(book)
        print("------------------------------")

    def view_all_members(self):
        """Displays a list of all registered members."""
        print("\n--- All Registered Members ---")
        if not self.members:
            print("No members registered.")
            return
            
        for member in self.members.values():
            print(member)
        print("--------------------------------")


def main():
    """Main function to run the Library Management System CLI."""
    library = Library()

    library.add_book("978-0743273565", "The Great Gatsby", "F. Scott Fitzgerald")
    library.add_book("978-0321765723", "The Lord of the Rings", "J.R.R. Tolkien")
    library.add_book("978-0321765724", "The Lord of the Flies", "William Golding")
    library.add_book("9To-0452284234", "1984", "George Orwell")
    library.add_book("978-0140280082", "Brave New World", "Aldous Huxley")
    library.add_member("m001", "Alice Smith")
    library.add_member("m002", "Bob Johnson")

    while True:
        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Check Out Book")
        print("4. Return Book")
        print("5. Search Book by Title (Prefix)")
        print("6. View All Books")
        print("7. View All Members")
        print("8. Exit")
        
        choice = input("Enter your choice (1-8): ")
        
        if choice == '1':
            isbn = input("Enter ISBN: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            library.add_book(isbn, title, author)
            
        elif choice == '2':
            member_id = input("Enter Member ID: ")
            name = input("Enter Name: ")
            library.add_member(member_id, name)
            
        elif choice == '3':
            member_id = input("Enter Member ID: ")
            isbn = input("Enter Book ISBN: ")
            library.check_out_book(member_id, isbn)
            
        elif choice == '4':
            member_id = input("Enter Member ID: ")
            isbn = input("Enter Book ISBN: ")
            library.return_book(member_id, isbn)
            
        elif choice == '5':
            prefix = input("Enter Book Title Prefix: ")
            library.search_book_by_title(prefix)
            
        elif choice == '6':
            library.view_all_books()
            
        elif choice == '7':
            library.view_all_members()
            
        elif choice == '8':
            
            print("\nThank you for using the Library Management System. Goodbye!")
            break
            
        else:
            print("\n[Error] Invalid choice. Please enter a number between 1 and 8.")

if __name__ == "__main__":
    main()