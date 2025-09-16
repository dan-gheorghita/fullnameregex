# FullNameRegex.py

**Code Analysis: Name Validation with Regular Expressions**

This Python code validates a list of names against a specific pattern using regular expressions. The goal is to identify names that match the pattern and print them.

**Breakdown:**

1. **Importing the `re` module**: The code imports the `re` module, which provides support for regular expressions in Python.
2. **Defining a test list**: A list of names (`test_list`) is defined, containing various test cases with different formatting.
3. **Compiling a regular expression pattern**: A regular expression pattern (`obj_regex`) is compiled using the `re.compile()` function. The pattern `^[A-Z][a-z]* Watanabe$` matches names that:
	* Start with a capital letter (`[A-Z]`)
	* Followed by zero or more lowercase letters (`[a-z]*`)
	* End with the string " Watanabe" (including a space)
4. **Iterating