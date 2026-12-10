'''
What is regular expression?

Regular expressions (regex) are sequences of characters that define a search pattern. 
They are commonly used for string matching, searching, and manipulation. 
In Python, the `re` module provides support for working with regular expressions.
'''

import re

# illustration 1: simple pattern matching : searching for the word "hello"
pattern = r"hello"
text = "Hello, World!"
match = re.search(pattern, text, re.IGNORECASE)
if match:
    print("Match found:", match.group())
else:
    print("No match found.")


# \w matches any word character (alphanumeric + underscore)
# \b matches a word boundary
# \w+ matches one or more word characters
# \w*\b matches zero or more word characters followed by a word boundary
# illustration 2: find all occurrences : finding all words containing the letter "o"
pattern = r"\b\w+o\w*\b"
text = "Hello, World! How are you doing today one?"
matches = re.findall(pattern, text, re.IGNORECASE)
print("Matches found:", matches)

# illustration 3: replacing all occurrences of a pattern : replacing all words containing the letter "o" with "X"
pattern = r"\b\w+o\w*\b"
text = "Hello, World! How are you doing today one?"
replaced_text = re.sub(pattern, "X", text, flags=re.IGNORECASE)
print("Replaced text:", replaced_text)

# illustration 4:  searhc for numbers from a string
message = "I have 2 apples and 3 oranges. my phone number is 123-456-7890."
pattern = r"\d+"
numbers = re.findall(pattern, message)
print("Numbers found:", numbers)

# illustration 5: extracting phone numbers from a string
pattern = r"\d{3}-\d{3}-\d{4}"
phone_numbers = re.findall(pattern, message)
print("Phone numbers found:", phone_numbers)