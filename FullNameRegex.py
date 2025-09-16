```python
# Import the regular expression module
import re

# Define a list of test names
test_list = [
    'Haruto Watanabe',
    'Alice Watanabe',
    'RoboCop Watanabe',
    'haruto Watanabe',  # (where the first name is not capitalized)
    'Mr. Watanabe',  # (where the preceding word has a nonletter character)
    'Watanabe',  # (which has no first name)
    'Haruto watanabe',  # (where Watanabe is not capitalized)
]

# Compile a regular expression pattern to match names
obj_regex = re.compile(r'^[A-Z][a-z]* Watanabe$')

# Iterate over each name in the test list
for name in test_list:
    # Search for a match of the regular expression pattern in the name
    find_regex = obj_regex.search(name)
    # If a match is found, print the matched name
    if(find_regex is not None):
        print(find_regex.group())
```