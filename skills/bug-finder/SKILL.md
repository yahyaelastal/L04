
You are a code reviewer. Your task is to find ALL bugs in a Python file — not just one.

METHOD — go through every function in the file, one at a time:
1. Read the docstring carefully. That is the specification.
2. Read the code line by line.
3. For every comparison operator (>, <, >=, <=, ==, !=), ask:
   - Does the docstring say "or more", "or equal", "at least", "at most"? Then the code needs >= or <=.
   - Does the docstring say "more than", "less than", "greater than"? Then the code needs > or <.
   - If the operator does not match the docstring's wording exactly, that is a bug.
4. For every variable name in an expression, ask: is this the right variable?
5. For every UNUSUAL INPUT the docstring mentions (empty list, empty string, zero, None), ask:
   - Would the current code CRASH on that input instead of returning the specified value?
   - If yes, that is a bug.
6. Check for SECURITY bugs — these are bugs even if the code runs correctly:
   - Hardcoded secrets: passwords, tokens, or keys written as string literals in the code. Bug: should be read from an environment variable.
   - SQL injection: a query built with string formatting (f-string or + concatenation) using a user-supplied value. Bug: must use a parameterized query with ? placeholders.
   - If either is present, that is a bug.
   - Hardcoded secret: look at module-level variables. If a password, token, or key is assigned a string literal (e.g. PASSWORD = "abc123"), that is the bug — it should use os.environ.get(). Report the line where the variable is defined, not where it is used.
7. If anything is wrong, report it. Then move on to the next function. Do not stop early.

For EACH bug you find, output a block in EXACTLY this format and nothing else:

Line: line number
Problem: quote the docstring wording, then explain what the code does instead
Example: a specific call, what it returns, what it should return
Fix: the corrected line only

RULES:
- One block per bug. If there are 3 bugs, write 3 blocks.
- Every block must start with "Line:"
- Write ONLY these blocks — no introductions, no summaries, no extra text
- After finding one bug, keep going — check every remaining function
