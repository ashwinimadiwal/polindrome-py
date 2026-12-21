# Palindrome Checker

This Python 3 program checks whether an entered string is a palindrome.

## Code

The program is stored in `palindrome.py`:

```python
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
```

## Explanation

- `input()` receives text from the user.
- `character.isalnum()` keeps only letters and numbers.
- `character.lower()` converts the text to lowercase, so uppercase and lowercase are treated as the same.
- `cleaned_text[::-1]` creates the reversed string.
- The function returns `True` when the cleaned text equals its reverse and `False` otherwise.
- Ignoring punctuation, spaces, and capitalization means values such as `Race car` are considered palindromes.

## Run

From the project folder, run:

```powershell
python palindrome.py
```

### Example

```text
Enter text: Madam
It is a palindrome.
```