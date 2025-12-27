# ЧИ ПАЛІНДРОМ
from collections import deque


def is_palindrome(text: str) -> bool:
    """Перевіряє, чи є рядок паліндромом"""
    # Нормалізація рядка
    normalized = "".join(char.lower() for char in text if char != " ")

    char_deque = deque(normalized)

    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False

    return True


# Тести
if __name__ == "__main__":
    test_strings = [
        "Казак",
        "А роза упала на лапу Азора",
        "Python",
        "12321",
        "12345"
    ]

    for s in test_strings:
        print(f"'{s}' → {is_palindrome(s)}")
