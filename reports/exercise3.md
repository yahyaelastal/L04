# Bug reports for exercise3.py

Line: 3
Problem: The docstring states "An empty list has average 0", but the code divides by `len(numbers)`, which would cause a `ZeroDivisionError` when the list is empty. The code should return 0 for an empty list instead of crashing.
Example: average([]) returns a ZeroDivisionError, but should return 0
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: The docstring states "or "" if the text is empty", but the code uses `text.split()[0]`, which will raise an IndexError when the text is empty (e.g., an empty string) because `split()` returns an empty list, and indexing `[0]` fails.
Example: first_word("") returns IndexError, but should return ""
Fix: return text.split()[0] if text.split() else ""

Line: 12
Problem: The docstring states "If total is 0, the result is 0", but the code divides by `total`, which would cause a ZeroDivisionError when total is 0.
Example: percent(5, 0) returns ZeroDivisionError, but should return 0
Fix: return part / total * 100 if total != 0 else 0
