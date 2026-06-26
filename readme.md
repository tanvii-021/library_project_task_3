# 📚 Simple Library System - Task 3 (Live API Integration)

## 📌 What is this project?
This is my submission for **Task 3: API Integration Project** for the Harzio Python Internship. 

In Task 1 and 2, the library system only worked with local files on my computer. For Task 3, I upgraded the system to connect to the live internet. It can now search for real books online, calculate their price using live currency exchange rates, and save those real books straight into my local library database.

## 🔗 What APIs Did We Integrate?
To make this work, I integrated two different live APIs using Python's `requests` library:

1. **Open Library API:** * **What it does:** It acts as an internet book search engine. 
   * **Integration:** When the user types a topic (like "Python"), the code asks this API for a real book matching that topic and fetches the actual Title and Author.
2. **Exchange Rate API (ER-API):** * **What it does:** It provides real-time global currency values.
   * **Integration:** I integrated this to take a global USD book price and instantly convert it into Indian Rupees (INR) using the exact exchange rate of the day.

## ⚙️ What We Actually Did (How it Works)
Here is the step-by-step logic of what was added for Task 3:
* **Added Option 6 to the Menu:** Created a new option for "Live Internet Book Lookup".
* **Sending Requests:** Used `requests.get()` to talk to the API servers and fetch data.
* **Reading JSON Data:** The APIs send data back in a format called JSON. My code reads this JSON and turns it into standard Python dictionaries so we can pull out exactly what we need (like the title or the conversion rate).
* **Merging with Task 2:** After fetching the book and calculating the price, the program asks the user if they want to save it. If they say "yes", it uses the File Handling from Task 2 to permanently save that internet book into the `library_books.csv` file.

## 🚀 How to Run the Project
1. **Install Requests:** Since this uses the internet, you need the requests library. Run this in your terminal:
   ```bash
   pip install requests