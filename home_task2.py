from collections import deque


# Перевіряє, чи є рядок паліндромом, використовуючи collections.deque.
# Ігнорує регістр та пробіли для речень.
def check_palindrome(input_string):
    formatted_string = input_string.lower().replace(" ", "")
    char_deque = deque(formatted_string)

    while len(char_deque) > 1:
        left_char = char_deque.popleft()
        right_char = char_deque.pop()

        if left_char != right_char:
            return False

    return True


# Тестування
def main():
    sentenses = [
        "Дід",                          # Паліндром
        "Пилип",                        # Паліндром
        "Пітон",                        # Не паліндром
        "Алла",                         # Парний паліндром
        "No lemon no melon",            # Паліндром речення
        "Алфавіт",
        "Козак",
        "Козак з казок",
        "Мир Рим"
    ]

    w: int = 0
    for word in sentenses:
        w = max(w, len(word))

    print(f"\n{'Рядок':<{w}} | {'Паліндром?'}")
    print("-" * (w) + "-+-" + "-" * (w))

    for text in sentenses:
        result = check_palindrome(text)
        status = "Так" if result else "Ні"
        print(f"{text:<{w}} | {status}")

    print("")


if __name__ == "__main__":
    main()
