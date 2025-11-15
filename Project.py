import datetime
import json
import os
from abc import ABC, abstractmethod


# File Handling Functions
def load_data(filename):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_data(filename, data):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

# Abstract Base Class
class Member(ABC):
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.__fine = 0  # Encapsulation
        self.borrowed_books = []
    
    @abstractmethod
    def calculate_fine(self, overdue_days):
        pass

    def get_fine(self):
        return self.__fine

    def add_fine(self, amount):
        self.__fine += amount

# Inheritance and Polymorphism
class StudentMember(Member):
    def calculate_fine(self, overdue_days):
        return overdue_days * 2  # Student fine rate

class FacultyMember(Member):
    def calculate_fine(self, overdue_days):
        return overdue_days * 1  # Faculty fine rate

# Library Class
class Library:
    def __init__(self):
        self.books = load_data("books.txt")
        self.members = load_data("members.txt")

    def save_books(self):
        save_data("books.txt", self.books)

    def save_members(self):
        save_data("members.txt", self.members)

    def add_book(self, title, author, copies=1):
        for book in self.books:
            if book["title"].lower() == title.lower() and book["author"].lower() == author.lower():
                book["copies"] += copies
                book["available"] += copies
                self.save_books()
                print(f"Updated '{title}' by {author} with {copies} more copies.")
                return
        
        book = {"title": title.title(), "author": author.title(), "copies": copies, "available": copies}
        self.books.append(book)
        self.save_books()
        print(f"Book '{title}' by {author} added successfully with {copies} copies.")
    
    def remove_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower():
                if book["copies"] > 1:
                    book["copies"] -= 1
                    book["available"] -= 1
                else:
                    self.books.remove(book)
                self.save_books()
                print(f"Book '{title}' removed successfully.")
                return
        print("Book not found.")
    
    def update_book(self, old_title, new_title=None, new_author=None, new_copies=None):
        for book in self.books:
            if book["title"].lower() == old_title.lower():
                if new_title:
                    book["title"] = new_title.title()
                if new_author:
                    book["author"] = new_author.title()
                if new_copies is not None and new_copies >= 0:
                    book["copies"] = new_copies
                    book["available"] = min(book["available"], new_copies)
                self.save_books()
                print(f"Book '{old_title}' updated successfully.")
                return
        print("Book not found.")
    
    def search_book(self, keyword):
        found = False
        for book in self.books:
            if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower():
                print(f"Found: {book['title']} by {book['author']} (Copies: {book['copies']}, Available: {book['available']})")
                found = True
        if not found:
            print("No matching books found.")
    
    def add_member(self, member_id, name):
        for member in self.members:
            if member["member_id"] == member_id:
                print("Member ID already exists.")
                return
        
        new_member = {"member_id": member_id, "name": name, "borrowed_books": []}
        self.members.append(new_member)
        self.save_members()
        print(f"Member '{name}' added successfully.")
    
    def display_books(self):
        if not self.books:
            print("No books available.")
            return
        
        for book in self.books:
            print(f"Title: {book['title']}, Author: {book['author']}, Copies: {book['copies']}, Available: {book['available']}")
    
    def display_members(self):
        if not self.members:
            print("No members registered.")
            return
        
        for member in self.members:
            borrowed_books = ", ".join(member["borrowed_books"]) if member["borrowed_books"] else "None"
            print(f"ID: {member['member_id']}, Name: {member['name']}, Borrowed Books: {borrowed_books}")
    
    def borrow_book(self, member_id, book_title):
        for member in self.members:
            if member["member_id"] == member_id:
                for book in self.books:
                    if book["title"].lower() == book_title.lower() and book["available"] > 0:
                        book["available"] -= 1
                        member["borrowed_books"].append(book["title"])
                        self.save_books()
                        self.save_members()
                        print(f"Book '{book_title}' borrowed successfully by {member['name']}.")
                        return
                print("Book is not available.")
                return
        print("Member not found.")

# Menu-driven system
library = Library()
while True:
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Update Book")
    print("4. Search Book")
    print("5. Add Member")
    print("6. Borrow Book")
    print("7. Display Books")
    print("8. Display Members")
    print("9. Return Book")
    print("10. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        copies = int(input("Enter number of copies: "))
        library.add_book(title, author, copies)
    elif choice == '2':
        title = input("Enter book title to remove: ")
        library.remove_book(title)
    elif choice == '3':
        old_title = input("Enter current book title: ")
        new_title = input("Enter new title (press Enter to skip): ") or None
        new_author = input("Enter new author (press Enter to skip): ") or None
        new_copies = input("Enter new number of copies (press Enter to skip): ")
        new_copies = int(new_copies) if new_copies else None
        library.update_book(old_title, new_title, new_author, new_copies)
    elif choice == '4':
        keyword = input("Enter keyword to search: ")
        library.search_book(keyword)
    elif choice == '5':
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")
        library.add_member(member_id, name)
    elif choice == '6':
        member_id = input("Enter Member ID: ")
        book_title = input("Enter Book Title: ")
        library.borrow_book(member_id, book_title)
    elif choice == '7':
        library.display_books()
    elif choice == '8':
        library.display_members()
    elif choice == '10':
        print("Exiting Library Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
