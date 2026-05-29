from utils import validate_allowed_data
from emoticon_describer import describes_inputted_emoticon
"""
This program describes inputted emoticon by validating the correctness of the user's inputted data.
"""

allowed_data = [":-)", ":)", ":-(", ":(", ":-*", ":*", ":-P", ":P"]
print(
    describes_inputted_emoticon(
        validate_allowed_data("Input your emoticon", allowed_data, "Invalid choice. Please try again.")
    ))