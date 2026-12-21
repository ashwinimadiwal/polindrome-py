def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome, ignoring case and spaces."""
    cleaned_text = "".join(character.lower() for character in text if character.isalnum())
    return cleaned_text == cleaned_text[::-1]


if __name__ == "__main__":
    value = input("Enter text: ")

    if is_palindrome(value):
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")
