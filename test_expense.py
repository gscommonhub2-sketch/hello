import unittest
import json
import os
from expense import add_expense, get_all_expenses, DATA_FILE

class TestExpense(unittest.TestCase):

    def setUp(self):
        """Set up a clean data file for each test."""
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
        with open(DATA_FILE, "w") as f:
            json.dump([], f)

    def tearDown(self):
        """Clean up the data file after each test."""
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)

    def test_get_all_expenses_empty(self):
        """Test getting expenses when the file is empty."""
        self.assertEqual(get_all_expenses(), [])

    def test_add_expense(self):
        """Test adding a single expense."""
        add_expense("Test Expense", 10.50)
        expenses = get_all_expenses()
        self.assertEqual(len(expenses), 1)
        self.assertEqual(expenses[0]["description"], "Test Expense")
        self.assertEqual(expenses[0]["amount"], 10.50)

    def test_add_multiple_expenses(self):
        """Test adding multiple expenses."""
        add_expense("Expense 1", 5.00)
        add_expense("Expense 2", 15.25)
        expenses = get_all_expenses()
        self.assertEqual(len(expenses), 2)
        self.assertEqual(expenses[0]["description"], "Expense 1")
        self.assertEqual(expenses[1]["description"], "Expense 2")

if __name__ == "__main__":
    unittest.main()