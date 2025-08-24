#!/usr/bin/env python3

import unittest
from book import Book
from member import Member
from library import Library

class TestLibrarySystem(unittest.TestCase):
    
    def setUp(self):
        # Clear class variables for clean tests
        Book.all_books.clear()
        Member.all_members.clear()
        
        self.library = Library("Test Library")
        self.book1 = Book("Test Book 1", "Author 1", "1234567890123")
        self.book2 = Book("Test Book 2", "Author 2", "1234567890124")
        self.member1 = Member("Test Member 1", "M001")
        self.member2 = Member("Test Member 2", "M002")
    
    def test_book_creation(self):
        self.assertEqual(self.book1.title, "Test Book 1")
        self.assertEqual(self.book1.author, "Author 1")
        self.assertEqual(self.book1.isbn, "1234567890123")
        self.assertTrue(self.book1.is_available)
    
    def test_book_validation(self):
        with self.assertRaises(ValueError):
            Book("", "Author", "1234567890123")
        with self.assertRaises(ValueError):
            Book("Title", "", "1234567890123")
        with self.assertRaises(ValueError):
            Book("Title", "Author", "123")
    
    def test_member_creation(self):
        self.assertEqual(self.member1.name, "Test Member 1")
        self.assertEqual(self.member1.member_id, "M001")
        self.assertEqual(len(self.member1.borrowed_books), 0)
    
    def test_borrowing_system(self):
        # Test successful borrowing
        self.assertTrue(self.member1.borrow_book(self.book1))
        self.assertFalse(self.book1.is_available)
        self.assertEqual(self.book1.borrower, self.member1)
        self.assertIn(self.book1, self.member1.borrowed_books)
        
        # Test borrowing unavailable book
        self.assertFalse(self.member2.borrow_book(self.book1))
    
    def test_returning_system(self):
        self.member1.borrow_book(self.book1)
        
        # Test successful return
        self.assertTrue(self.member1.return_book(self.book1))
        self.assertTrue(self.book1.is_available)
        self.assertIsNone(self.book1.borrower)
        self.assertNotIn(self.book1, self.member1.borrowed_books)
    
    def test_library_operations(self):
        self.library.add_book(self.book1)
        self.library.add_book(self.book2)
        self.library.add_member(self.member1)
        
        self.assertEqual(self.library.total_books(), 2)
        self.assertEqual(self.library.total_members(), 1)
        self.assertEqual(len(self.library.available_books()), 2)
    
    def test_aggregate_methods(self):
        self.library.add_book(self.book1)
        self.library.add_book(self.book2)
        self.library.add_member(self.member1)
        
        self.member1.borrow_book(self.book1)
        
        self.assertEqual(len(self.library.available_books()), 1)
        self.assertEqual(len(self.library.borrowed_books()), 1)
        self.assertEqual(len(self.library.active_members()), 1)
    
    def test_class_methods(self):
        book3 = Book("Another Book", "Author 1", "1234567890125")
        
        found_books = Book.find_by_author("Author 1")
        self.assertEqual(len(found_books), 2)
        
        self.member1.borrow_book(self.book1)
        most_active = Member.most_active_member()
        self.assertEqual(most_active, self.member1)

if __name__ == "__main__":
    unittest.main()