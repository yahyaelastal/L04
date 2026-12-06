import os
import sqlite3
import subprocess

import pytest

import exercise4
from exercise4 import *


# bug report 1
def test_r1_check_admin():
    assert check_admin("wrong") == False


# bug report 2
def test_r2_sql_injection_exploit():
    import sqlite3
    # Create an in-memory database and insert a known user
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT, password TEXT)")
    db.execute("INSERT INTO users VALUES ('alice', 'pass123')")
    db.commit()
    
    # Malicious username for SQL injection
    malicious_username = "' OR '1'='1"
    
    # This should return a row (due to SQL injection) even though the user doesn't exist
    result = find_user(db, malicious_username)
    
    # The bug causes it to return a row when it shouldn't
    assert result is not None
