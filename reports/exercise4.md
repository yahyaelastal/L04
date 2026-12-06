# Bug reports for exercise4.py

Line: 4
Problem: "true if the password is the admin password" — the code checks if ADMIN_PASSWORD is not empty and compares the input password to ADMIN_PASSWORD. However, the docstring implies a direct match, but the condition `ADMIN_PASSWORD != ""` is incorrect because it will always be true (since ADMIN_PASSWORD is defined as "admin123"), and it does not actually validate the password. The condition should simply be `password == ADMIN_PASSWORD` to match the docstring. Additionally, the condition `ADMIN_PASSWORD != ""` is redundant and misleading — it does not validate the password at all, just checks if the string is non-empty.  
Example: check_admin("wrong") returns True (because ADMIN_PASSWORD is not empty), which is incorrect — it should return False.  
Fix: return password == ADMIN_PASSWORD

Line: 14
Problem: "The user's row, or None if the username does not exist" — the code uses string formatting to build a SQL query with user input directly, which is vulnerable to SQL injection. A user could supply a malicious username like `' OR '1'='1` to exploit the query. This is a security bug.  
Example: if username is `' OR '1'='1`, the query becomes `SELECT * FROM users WHERE username = ' OR '1'='1'`, which could return a row even if the user doesn't exist.  
Fix: use parameterized query, e.g., db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
