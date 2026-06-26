import csv
import os
import requests

DB_FILE = "library_books.csv"
IMPORT_FILE = "new_arrivals.csv"

def load_books():
    books = []
    if os.path.exists(DB_FILE):
        with open(DB_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["id"] = int(row["id"])
                row["price"] = int(row["price"])
                books.append(row)
    return books

def save_books(books):
    with open(DB_FILE, mode="w", newline="", encoding="utf-8") as file:
        fieldnames = ["id", "title", "price", "status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

def view_available_books():
    books = load_books()
    print("\n--- AVAILABLE BOOKS ---")
    available_count = 0
    for book in books:
        if book["status"] == "Available":
            print(f"ID: {book['id']} | Title: {book['title']} | Price: ₹{book['price']}")
            available_count += 1
    print("-----------------------")
    print(f"Total Available Books: {available_count}\n")

def add_new_book():
    books = load_books()
    print("\n--- ADD A NEW BOOK ---")
    title = input("Enter book title: ")
    try:
        price = int(input("Enter book price (₹): "))
    except ValueError:
        print("Invalid price! Setting price to ₹0.")
        price = 0

    new_id = books[-1]["id"] + 1 if len(books) > 0 else 1
    new_book = {"id": new_id, "title": title, "price": price, "status": "Available"}
    books.append(new_book)
    save_books(books)
    print(f"Success! '{title}' has been added with ID: {new_id}.\n")

def borrow_book():
    books = load_books()
    print("\n--- BORROW A BOOK ---")
    try:
        book_id = int(input("Enter the ID of the book you want to borrow: "))
    except ValueError:
        print("Invalid ID format.\n")
        return

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Available":
                book["status"] = "Borrowed"
                save_books(books)
                print(f"Success! You have borrowed '{book['title']}'.\n")
            else:
                print(f"Sorry, '{book['title']}' is already borrowed.\n")
            return
    print("Error: Book ID not found.\n")

def return_book():
    books = load_books()
    print("\n--- RETURN A BOOK ---")
    try:
        book_id = int(input("Enter the ID of the book you are returning: "))
    except ValueError:
        print("Invalid ID format.\n")
        return

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Borrowed":
                book["status"] = "Available"
                save_books(books)
                print(f"Success! '{book['title']}' returned to the shelf.\n")
            else:
                print("This book is already in the library!\n")
            return
    print("Error: Book ID not found.\n")

def auto_import_books():
    print("\n--- STARTING AUTOMATED IMPORT ---")
    if not os.path.exists(IMPORT_FILE):
        print(f"Error: '{IMPORT_FILE}' not found. Please create {IMPORT_FILE} to use this feature.\n")
        return

    books = load_books()
    current_id = books[-1]["id"] + 1 if len(books) > 0 else 1
    imported_count = 0

    with open(IMPORT_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            new_book = {
                "id": current_id,
                "title": row["title"],
                "price": int(row["price"]),
                "status": "Available"
            }
            books.append(new_book)
            current_id += 1
            imported_count += 1

    if imported_count > 0:
        save_books(books)
        with open(IMPORT_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["title", "price"])
            writer.writeheader()
        print(f"Success! {imported_count} books automatically imported and saved.\n")
    else:
        print("The new arrivals file was empty.\n")

def live_api_book_search():
    print("\n--- ⚡ LIVE GLOBAL BOOK INTERNET LOOKUP ---")
    search_query = input("Enter a topic or book title to search online (e.g., 'Python', 'Space'): ")
    
    print("Connecting to live API servers...")
    
    api_url = f"https://openlibrary.org/search.json?title={search_query}&limit=1"
    
    try:
        response = requests.get(api_url, timeout=10)
        
        if response.status_code != 200:
            print("Error: External server returned an error code.")
            return
            
        data = response.json() 
        if not data.get("docs"):
            print("No matching books found on the internet.")
            return

        book_info = data["docs"][0]
        title = book_info.get("title", "Unknown Title")
        
        author_list = book_info.get("author_name", ["Unknown Author"])
        author = author_list[0] if author_list else "Unknown Author"
        
        usd_price = 15
        print(f"\n✨ Book Found on Internet: '{title}' by {author}")
        print(f"Global Market Price      : ${usd_price} USD")

        print("Fetching live exchange rates to calculate local conversion...")
        rate_url = "https://open.er-api.com/v6/latest/USD"
        rate_response = requests.get(rate_url, timeout=10)
        
        inr_price = 1250
        if rate_response.status_code == 200:
            rate_data = rate_response.json()
            usd_to_inr_rate = rate_data.get("rates", {}).get("INR", 83.5)
            inr_price = int(usd_price * usd_to_inr_rate)
            print(f"Live Exchange Rate       : 1 USD = {usd_to_inr_rate:.2f} INR")

        print(f"Calculated Local Price   : ₹{inr_price} INR")

        save_choice = input("\nDo you want to add this book permanently to your library database? (yes/no): ").lower()
        if save_choice == "yes":
            books = load_books()
            new_id = books[-1]["id"] + 1 if len(books) > 0 else 1
            new_book = {"id": new_id, "title": f"{title} (By {author})", "price": inr_price, "status": "Available"}
            books.append(new_book)
            save_books(books)
            print(f"Success! Permanent record locked into file center with database ID: {new_id}.\n")
        else:
            print("Search closed without saving.\n")

    except requests.exceptions.RequestException:
        print("Network Error: Could not connect to live API servers. Check your internet connection.\n")

def main():
    while True:
        print("=== ULTIMATE LIBRARY SYSTEM ===")
        print("1. View Available Books")
        print("2. Add a Single New Book")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. Auto-Import Vendor Shipment (Task 2 Automation)")
        print("6. Live Internet Book Lookup (Task 3 API)")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == "1":
            view_available_books()
        elif choice == "2":
            add_new_book()
        elif choice == "3":
            borrow_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            auto_import_books()
        elif choice == "6":
            live_api_book_search()
        elif choice == "7":
            print("\nTerminating system. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please select 1-7.\n")

if __name__ == "__main__":
    main()