# ============================================================
#        AUSTRALIAN LIBRARY MANAGEMENT SYSTEM
#        Built for Beginners - Uses Basic Python Only
# ============================================================

import os
import datetime

# ─────────────────────────────────────────────
#  DATA STORAGE  (we use simple lists & dicts)
# ─────────────────────────────────────────────

# Each user is a dictionary
users = [
    {
        "id": "U001",
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "password": "alice123",
        "phone": "0412 345 678",
        "address": "12 Main St, Sydney NSW 2000",
        "is_australian": True,
        "is_staff": False,
        "borrowed_books": [],      # list of book ISBNs
        "reserved_books": [],      # list of book ISBNs
        "due_dates": {}            # {isbn: due_date_string}
    },
    {
        "id": "U002",
        "name": "Bob Smith",
        "email": "bob@example.com",
        "password": "bob123",
        "phone": "0423 456 789",
        "address": "5 Queen St, Melbourne VIC 3000",
        "is_australian": True,
        "is_staff": False,
        "borrowed_books": [],
        "reserved_books": [],
        "due_dates": {}
    },
    {
        "id": "STAFF01",
        "name": "Librarian Sara",
        "email": "sara@library.com",
        "password": "staff123",
        "phone": "0299 000 001",
        "address": "Library HQ, Brisbane QLD 4000",
        "is_australian": True,
        "is_staff": True,
        "borrowed_books": [],
        "reserved_books": [],
        "due_dates": {}
    }
]

# Each book is a dictionary
books = [
    {
        "isbn": "978-0-7432-7356-5",
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "genre": "Classic Fiction",
        "year": 1925,
        "status": "available",   # available / borrowed / reserved
        "borrowed_by": None,
        "reserved_by": None
    },
    {
        "isbn": "978-0-316-76948-0",
        "title": "The Catcher in the Rye",
        "author": "J.D. Salinger",
        "genre": "Classic Fiction",
        "year": 1951,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    },
    {
        "isbn": "978-0-06-112008-4",
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "genre": "Classic Fiction",
        "year": 1960,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    },
    {
        "isbn": "978-0-7432-7357-2",
        "title": "1984",
        "author": "George Orwell",
        "genre": "Dystopian",
        "year": 1949,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    },
    {
        "isbn": "978-0-452-28423-4",
        "title": "Brave New World",
        "author": "Aldous Huxley",
        "genre": "Dystopian",
        "year": 1932,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    },
    {
        "isbn": "978-0-7432-7358-9",
        "title": "Python Programming",
        "author": "Guido van Rossum",
        "genre": "Technology",
        "year": 2020,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    },
    {
        "isbn": "978-0-7432-7359-6",
        "title": "Deep Learning",
        "author": "Ian Goodfellow",
        "genre": "Technology",
        "year": 2016,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    },
    {
        "isbn": "978-0-525-55360-5",
        "title": "The Midnight Library",
        "author": "Matt Haig",
        "genre": "Contemporary Fiction",
        "year": 2020,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    }
]

# Notifications list (each is a dict)
notifications = []

# ─────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────

def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_line(char="─", length=55):
    """Prints a decorative line."""
    print(char * length)

def print_header(title):
    """Prints a nice header box."""
    clear_screen()
    print_line("═")
    print(f"  📚  AUSTRALIAN LIBRARY SYSTEM  📚")
    print_line("═")
    print(f"  {title}")
    print_line("─")

def press_enter():
    """Waits for the user to press Enter."""
    input("\n  Press Enter to continue...")

def get_today():
    """Returns today's date as a string."""
    return datetime.date.today().strftime("%d/%m/%Y")

def get_due_date():
    """Returns the due date (14 days from today) as a string."""
    due = datetime.date.today() + datetime.timedelta(days=14)
    return due.strftime("%d/%m/%Y")

def find_user_by_email(email):
    """Finds and returns a user by their email address."""
    for user in users:
        if user["email"].lower() == email.lower():
            return user
    return None

def find_user_by_id(user_id):
    """Finds and returns a user by their ID."""
    for user in users:
        if user["id"] == user_id:
            return user
    return None

def find_book_by_isbn(isbn):
    """Finds and returns a book by its ISBN."""
    for book in books:
        if book["isbn"] == isbn:
            return book
    return None

def generate_user_id():
    """Creates a new unique user ID."""
    return "U" + str(len(users) + 1).zfill(3)

def add_notification(user_id, message):
    """Saves a notification for a user."""
    notifications.append({
        "user_id": user_id,
        "message": message,
        "date": get_today()
    })

# ─────────────────────────────────────────────
#  AUTHENTICATION
# ─────────────────────────────────────────────

def register():
    """Allows a new user to register for a library membership."""
    print_header("NEW MEMBER REGISTRATION")
    print("  Note: Membership is open to Australian residents only.\n")

    name    = input("  Full Name        : ").strip()
    email   = input("  Email Address    : ").strip()
    phone   = input("  Phone Number     : ").strip()
    address = input("  Home Address     : ").strip()
    password = input("  Choose Password  : ").strip()

    # Check if Australian resident
    resident = input("  Are you an Australian resident? (yes/no): ").strip().lower()
    if resident != "yes":
        print("\n  ❌  Sorry, membership is only available to Australian residents.")
        press_enter()
        return

    # Check if email already registered
    if find_user_by_email(email):
        print("\n  ❌  This email is already registered. Please log in.")
        press_enter()
        return

    # Check fields are not empty
    if not name or not email or not phone or not address or not password:
        print("\n  ❌  All fields are required.")
        press_enter()
        return

    # Create new user
    new_user = {
        "id": generate_user_id(),
        "name": name,
        "email": email,
        "password": password,
        "phone": phone,
        "address": address,
        "is_australian": True,
        "is_staff": False,
        "borrowed_books": [],
        "reserved_books": [],
        "due_dates": {}
    }
    users.append(new_user)

    print(f"\n  ✅  Welcome, {name}! Your Member ID is: {new_user['id']}")
    press_enter()

def login():
    """Logs in a user and returns their user dictionary, or None."""
    print_header("MEMBER LOGIN")

    email    = input("  Email    : ").strip()
    password = input("  Password : ").strip()

    user = find_user_by_email(email)

    if user and user["password"] == password:
        print(f"\n  ✅  Welcome back, {user['name']}!")
        press_enter()
        return user
    else:
        print("\n  ❌  Invalid email or password. Please try again.")
        press_enter()
        return None

# ─────────────────────────────────────────────
#  BOOK SEARCH
# ─────────────────────────────────────────────

def search_books():
    """Lets users search for books by title, author, genre, or ISBN."""
    print_header("SEARCH BOOKS")
    print("  Search by:  1) Title   2) Author   3) Genre   4) ISBN\n")

    choice = input("  Your choice: ").strip()
    keyword = input("  Enter search term: ").strip().lower()

    results = []

    for book in books:
        if choice == "1" and keyword in book["title"].lower():
            results.append(book)
        elif choice == "2" and keyword in book["author"].lower():
            results.append(book)
        elif choice == "3" and keyword in book["genre"].lower():
            results.append(book)
        elif choice == "4" and keyword in book["isbn"].lower():
            results.append(book)

    print_line()
    if not results:
        print("  No books found matching your search.")
    else:
        print(f"  Found {len(results)} book(s):\n")
        for b in results:
            status_icon = "✅" if b["status"] == "available" else ("📖" if b["status"] == "borrowed" else "🔖")
            print(f"  {status_icon} [{b['isbn']}]")
            print(f"     Title  : {b['title']}")
            print(f"     Author : {b['author']}")
            print(f"     Genre  : {b['genre']} | Year: {b['year']}")
            print(f"     Status : {b['status'].upper()}")
            print_line("·")

    press_enter()

def view_all_books():
    """Displays all books in the library."""
    print_header("ALL LIBRARY BOOKS")

    for b in books:
        status_icon = "✅" if b["status"] == "available" else ("📖" if b["status"] == "borrowed" else "🔖")
        print(f"  {status_icon} {b['title']}  —  {b['author']}")
        print(f"     ISBN: {b['isbn']}  |  Genre: {b['genre']}  |  Status: {b['status'].upper()}")
        print_line("·")

    press_enter()

# ─────────────────────────────────────────────
#  MEMBER ACTIONS
# ─────────────────────────────────────────────

def borrow_book(current_user):
    """Allows a member to borrow an available book."""
    print_header("BORROW A BOOK")

    # Check borrow limit (max 2 books)
    if len(current_user["borrowed_books"]) >= 2:
        print("  ❌  You have already borrowed 2 books (the maximum allowed).")
        print("       Please return a book before borrowing another.")
        press_enter()
        return

    isbn = input("  Enter the ISBN of the book to borrow: ").strip()
    book = find_book_by_isbn(isbn)

    if not book:
        print("  ❌  Book not found. Please check the ISBN.")
        press_enter()
        return

    if book["status"] != "available":
        print(f"  ❌  Sorry, '{book['title']}' is currently {book['status']}.")
        print("       You can reserve it instead (Option 5 in the menu).")
        press_enter()
        return

    # Borrow the book
    book["status"] = "borrowed"
    book["borrowed_by"] = current_user["id"]
    current_user["borrowed_books"].append(isbn)
    due = get_due_date()
    current_user["due_dates"][isbn] = due

    print(f"\n  ✅  You have successfully borrowed: '{book['title']}'")
    print(f"  📅  Due Date: {due}")
    press_enter()

def return_book(current_user):
    """Allows a member to return a borrowed book."""
    print_header("RETURN A BOOK")

    if not current_user["borrowed_books"]:
        print("  ℹ️   You have no books to return.")
        press_enter()
        return

    print("  Your currently borrowed books:\n")
    for isbn in current_user["borrowed_books"]:
        book = find_book_by_isbn(isbn)
        due = current_user["due_dates"].get(isbn, "Unknown")
        print(f"   • {book['title']}  |  ISBN: {isbn}  |  Due: {due}")

    print_line()
    isbn = input("  Enter ISBN of book to return: ").strip()
    book = find_book_by_isbn(isbn)

    if not book or isbn not in current_user["borrowed_books"]:
        print("  ❌  This book is not in your borrowed list.")
        press_enter()
        return

    # Return the book
    book["status"] = "available"
    book["borrowed_by"] = None
    current_user["borrowed_books"].remove(isbn)
    current_user["due_dates"].pop(isbn, None)

    # Check if someone has reserved this book
    for user in users:
        if isbn in user["reserved_books"]:
            user["reserved_books"].remove(isbn)
            book["status"] = "reserved"
            book["reserved_by"] = user["id"]
            add_notification(user["id"], f"Good news! '{book['title']}' is now available for you to collect.")
            print(f"  📢  '{book['title']}' has been reserved by another member — they have been notified.")
            break

    print(f"\n  ✅  Thank you for returning: '{book['title']}'")
    press_enter()

def reserve_book(current_user):
    """Allows a member to reserve a book that is currently unavailable."""
    print_header("RESERVE A BOOK")

    isbn = input("  Enter ISBN of book to reserve: ").strip()
    book = find_book_by_isbn(isbn)

    if not book:
        print("  ❌  Book not found.")
        press_enter()
        return

    if book["status"] == "available":
        print("  ℹ️   This book is currently available! You can borrow it directly (no need to reserve).")
        press_enter()
        return

    if isbn in current_user["reserved_books"]:
        print("  ℹ️   You have already reserved this book.")
        press_enter()
        return

    current_user["reserved_books"].append(isbn)
    print(f"\n  ✅  '{book['title']}' has been reserved for you.")
    print("       You will be notified when it becomes available.")
    press_enter()

def view_notifications(current_user):
    """Displays all notifications for the current user."""
    print_header("MY NOTIFICATIONS")

    my_notes = [n for n in notifications if n["user_id"] == current_user["id"]]

    if not my_notes:
        print("  ℹ️   You have no notifications.")
    else:
        for n in my_notes:
            print(f"  🔔  [{n['date']}]  {n['message']}")
            print_line("·")

    press_enter()

def view_my_account(current_user):
    """Displays the member's account details and book status."""
    print_header("MY ACCOUNT")

    print(f"  Name     : {current_user['name']}")
    print(f"  ID       : {current_user['id']}")
    print(f"  Email    : {current_user['email']}")
    print(f"  Phone    : {current_user['phone']}")
    print(f"  Address  : {current_user['address']}")
    print_line()

    print("  BORROWED BOOKS:")
    if current_user["borrowed_books"]:
        for isbn in current_user["borrowed_books"]:
            book = find_book_by_isbn(isbn)
            due = current_user["due_dates"].get(isbn, "N/A")
            print(f"   • {book['title']}  |  Due: {due}")
    else:
        print("   None")

    print("\n  RESERVED BOOKS:")
    if current_user["reserved_books"]:
        for isbn in current_user["reserved_books"]:
            book = find_book_by_isbn(isbn)
            print(f"   • {book['title']}  |  Status: {book['status'].upper()}")
    else:
        print("   None")

    press_enter()

def update_account(current_user):
    """Allows the member to update their phone, address, or password."""
    print_header("UPDATE MY ACCOUNT")
    print("  What would you like to update?")
    print("  1) Phone Number")
    print("  2) Address")
    print("  3) Password")
    print("  4) Back")
    print_line()

    choice = input("  Your choice: ").strip()

    if choice == "1":
        new_phone = input("  New Phone Number: ").strip()
        current_user["phone"] = new_phone
        print("  ✅  Phone number updated.")

    elif choice == "2":
        new_address = input("  New Address: ").strip()
        current_user["address"] = new_address
        print("  ✅  Address updated.")

    elif choice == "3":
        old_pass = input("  Current Password: ").strip()
        if old_pass != current_user["password"]:
            print("  ❌  Incorrect current password.")
            press_enter()
            return
        new_pass = input("  New Password: ").strip()
        current_user["password"] = new_pass
        print("  ✅  Password updated.")

    elif choice == "4":
        return

    press_enter()

# ─────────────────────────────────────────────
#  STAFF (ADMIN) ACTIONS
# ─────────────────────────────────────────────

def add_book():
    """Allows staff to add a new book to the library."""
    print_header("ADD NEW BOOK  [Staff]")

    isbn   = input("  ISBN   : ").strip()
    title  = input("  Title  : ").strip()
    author = input("  Author : ").strip()
    genre  = input("  Genre  : ").strip()
    year   = input("  Year   : ").strip()

    if find_book_by_isbn(isbn):
        print("  ❌  A book with this ISBN already exists.")
        press_enter()
        return

    new_book = {
        "isbn": isbn,
        "title": title,
        "author": author,
        "genre": genre,
        "year": year,
        "status": "available",
        "borrowed_by": None,
        "reserved_by": None
    }
    books.append(new_book)
    print(f"\n  ✅  '{title}' has been added to the library.")
    press_enter()

def update_book():
    """Allows staff to update book details or mark it as damaged/lost."""
    print_header("UPDATE BOOK INFO  [Staff]")

    isbn = input("  Enter ISBN of book to update: ").strip()
    book = find_book_by_isbn(isbn)

    if not book:
        print("  ❌  Book not found.")
        press_enter()
        return

    print(f"\n  Current Info:")
    print(f"  Title : {book['title']}  |  Author: {book['author']}")
    print(f"  Genre : {book['genre']}   |  Status: {book['status']}")
    print_line()
    print("  What to update?  1) Title  2) Author  3) Genre  4) Mark Damaged  5) Mark Lost  6) Back")

    choice = input("  Your choice: ").strip()

    if choice == "1":
        book["title"] = input("  New Title: ").strip()
        print("  ✅  Title updated.")
    elif choice == "2":
        book["author"] = input("  New Author: ").strip()
        print("  ✅  Author updated.")
    elif choice == "3":
        book["genre"] = input("  New Genre: ").strip()
        print("  ✅  Genre updated.")
    elif choice == "4":
        book["status"] = "damaged"
        print("  ✅  Book marked as damaged.")
    elif choice == "5":
        book["status"] = "lost"
        print("  ✅  Book marked as lost.")

    press_enter()

def view_all_members():
    """Allows staff to view all registered members."""
    print_header("ALL MEMBERS  [Staff]")

    members = [u for u in users if not u["is_staff"]]
    print(f"  Total members: {len(members)}\n")

    for u in members:
        print(f"  👤  {u['name']}  (ID: {u['id']})")
        print(f"     Email: {u['email']}  |  Phone: {u['phone']}")
        print(f"     Borrowed: {len(u['borrowed_books'])}  |  Reserved: {len(u['reserved_books'])}")
        print_line("·")

    press_enter()

def generate_reports():
    """Generates library usage reports for staff."""
    print_header("LIBRARY REPORTS  [Staff]")

    total_books     = len(books)
    available       = sum(1 for b in books if b["status"] == "available")
    borrowed        = sum(1 for b in books if b["status"] == "borrowed")
    reserved        = sum(1 for b in books if b["status"] == "reserved")
    damaged_lost    = sum(1 for b in books if b["status"] in ("damaged", "lost"))
    total_members   = sum(1 for u in users if not u["is_staff"])

    print(f"  📊  INVENTORY REPORT  ({get_today()})")
    print(f"  Total Books     : {total_books}")
    print(f"  Available       : {available}")
    print(f"  Currently Borrowed : {borrowed}")
    print(f"  Reserved        : {reserved}")
    print(f"  Damaged / Lost  : {damaged_lost}")
    print_line()

    print(f"  👥  USER STATISTICS")
    print(f"  Total Members   : {total_members}")
    print(f"  Active Borrows  : {borrowed}")
    print_line()

    print(f"  📖  CURRENTLY BORROWED BOOKS")
    for b in books:
        if b["status"] == "borrowed":
            borrower = find_user_by_id(b["borrowed_by"])
            name = borrower["name"] if borrower else "Unknown"
            due  = borrower["due_dates"].get(b["isbn"], "N/A") if borrower else "N/A"
            print(f"   • {b['title']}  →  Borrowed by: {name}  |  Due: {due}")

    press_enter()

def check_overdue():
    """Staff can check for overdue books."""
    print_header("OVERDUE BOOKS  [Staff]")

    today = datetime.date.today()
    found = False

    for user in users:
        for isbn, due_str in user["due_dates"].items():
            due_date = datetime.datetime.strptime(due_str, "%d/%m/%Y").date()
            if today > due_date:
                found = True
                book = find_book_by_isbn(isbn)
                days_late = (today - due_date).days
                print(f"  ⚠️   OVERDUE: '{book['title']}'")
                print(f"       Borrower : {user['name']}  |  Due: {due_str}  |  {days_late} day(s) late")
                print_line("·")
                add_notification(user["id"], f"Reminder: '{book['title']}' is {days_late} day(s) overdue. Please return it.")

    if not found:
        print("  ✅  No overdue books at this time.")

    press_enter()

# ─────────────────────────────────────────────
#  MENUS
# ─────────────────────────────────────────────

def member_menu(current_user):
    """Main menu for library members."""
    while True:
        print_header(f"MEMBER MENU  —  {current_user['name']}")
        print("  1)  Search for a Book")
        print("  2)  View All Books")
        print("  3)  Borrow a Book")
        print("  4)  Return a Book")
        print("  5)  Reserve a Book")
        print("  6)  My Account")
        print("  7)  Update Account Details")
        print("  8)  My Notifications")
        print("  9)  Logout")
        print_line()
        choice = input("  Your choice: ").strip()

        if   choice == "1": search_books()
        elif choice == "2": view_all_books()
        elif choice == "3": borrow_book(current_user)
        elif choice == "4": return_book(current_user)
        elif choice == "5": reserve_book(current_user)
        elif choice == "6": view_my_account(current_user)
        elif choice == "7": update_account(current_user)
        elif choice == "8": view_notifications(current_user)
        elif choice == "9":
            print("  👋  Goodbye! See you soon.")
            press_enter()
            break
        else:
            print("  ❌  Invalid choice. Please try again.")
            press_enter()

def staff_menu(current_user):
    """Main menu for library staff."""
    while True:
        print_header(f"STAFF MENU  —  {current_user['name']}")
        print("  1)  Search for a Book")
        print("  2)  View All Books")
        print("  3)  Add New Book")
        print("  4)  Update Book Information")
        print("  5)  View All Members")
        print("  6)  Generate Reports")
        print("  7)  Check Overdue Books")
        print("  8)  Logout")
        print_line()
        choice = input("  Your choice: ").strip()

        if   choice == "1": search_books()
        elif choice == "2": view_all_books()
        elif choice == "3": add_book()
        elif choice == "4": update_book()
        elif choice == "5": view_all_members()
        elif choice == "6": generate_reports()
        elif choice == "7": check_overdue()
        elif choice == "8":
            print("  👋  Goodbye!")
            press_enter()
            break
        else:
            print("  ❌  Invalid choice. Please try again.")
            press_enter()

def main_menu():
    """The main entry point of the application."""
    while True:
        print_header("WELCOME")
        print("  📚  Australian Library Management System")
        print("  ─────────────────────────────────────────")
        print("  1)  Login")
        print("  2)  Register as New Member")
        print("  3)  Exit")
        print_line()
        choice = input("  Your choice: ").strip()

        if choice == "1":
            user = login()
            if user:
                if user["is_staff"]:
                    staff_menu(user)
                else:
                    member_menu(user)

        elif choice == "2":
            register()

        elif choice == "3":
            clear_screen()
            print_line("═")
            print("  Thank you for using the Australian Library System!")
            print("  Have a great day! 📚")
            print_line("═")
            break

        else:
            print("  ❌  Invalid choice. Please enter 1, 2, or 3.")
            press_enter()

# ─────────────────────────────────────────────
#  START THE APPLICATION
# ─────────────────────────────────────────────

if __name__ == "__main__":
    main_menu()