"""
Example: Buggy code for demo purposes
Run: mimo review examples/sample_buggy.py
"""

import os
import sqlite3


# BAD: SQL injection vulnerability
def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"  # Vulnerability!
    cursor.execute(query)
    return cursor.fetchone()


# BAD: Password stored in plain text
def create_user(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users VALUES (?, ?)",
        (username, password)  # Should be hashed!
    )
    conn.commit()


# BAD: Division without zero check, no type hints
def calculate_average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)  # ZeroDivisionError if empty list!


# BAD: Hardcoded credentials
API_KEY = "sk-1234567890abcdef"
DATABASE_URL = "postgresql://admin:password123@localhost/mydb"


# BAD: Catching all exceptions silently
def read_config(path):
    try:
        with open(path) as f:
            return f.read()
    except:  # Too broad!
        pass  # Silent failure


# BAD: O(n²) when O(n) is possible
def find_duplicates(items):
    duplicates = []
    for i in range(len(items)):
        for j in range(len(items)):  # Inefficient nested loop
            if i != j and items[i] == items[j]:
                if items[i] not in duplicates:
                    duplicates.append(items[i])
    return duplicates
