def count_vowels(s: str) -> int:
    """
    Count the number of vowels (a, e, i, o, u) in the string.
    Case insensitive.
    """
    # Your implementation here
    count = 0                                                                                                                  
    for i in s:
        if i in 'aeiou':
            count += 1
    return count

def is_palindrome(s: str) -> bool:
    """
    Check if the string is a palindrome (reads same forwards and backwards).
    Ignore spaces and case.
    """
    # Your implementation here
    back = ''.join(s[::-1].lower().split())
    if back == ''.join(s.lower().split()):
        return True
    return False

def word_frequency(text: str) -> dict:
    """
    Return a dictionary with word frequencies in the text.
    Convert to lowercase and remove punctuation.
    """
    # Your implementation here
    text = text.lower()

    for char in ",.!?;:":
        text = text.replace(char, "")

    words = text.split()
    frequencies = {}

    for word in words:
        if word in frequencies:
            frequencies[word] += 1
        else:
            frequencies[word] = 1

    return frequencies

def longest_word(text: str) -> str:
    """
    Find and return the longest word in the text.
    If multiple words tie, return the first one found.
    """
    # Your implementation here
    log = text.split()
    long = log[0]
    for word in log:
        if len(word) > len(long):
            long = word
    return long


print(count_vowels("Hello World"))           # 3
print(is_palindrome("A man a plan a canal Panama"))  # True
print(word_frequency("the quick brown fox jumps over the lazy dog"))
# {'the': 2, 'quick': 1, 'brown': 1, 'fox': 1, 'jumps': 1, 'over': 1, 'lazy': 1, 'dog': 1}
print(longest_word("The quick brown fox"))   # "quick"