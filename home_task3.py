

#  Перевіряє рядок на симетричність дужок (), [], {}.
def check_brackets(expression: str) -> str:
    stack: list = []

    brackets: dict = {')': '(', ']': '[', '}': '{'}
    brackets_open: str = "({["
    brackets_closed: str = ")}]"

    for char in expression:
        if char in brackets_open:
            stack.append(char)
        elif char in brackets_closed:
            if not stack:
                return "Несиметрично"

            top_element = stack.pop()
            if brackets[char] != top_element:
                return "Несиметрично"

    if stack:
        return "Несиметрично"
    return "Симетрично"


def main():
    test_list: list = [
        "( ){[ 1 ]( 1 + 3 )( ){ }}",
        "( 23 ( 2 - 3);",
        "( 11 }"
    ]

    w: int = 0
    for word in test_list:
        w = max(w, len(word))

    print(f"\n{'Вираз':<{w}} | {'Результат'}")
    print("-" * (w) + "-+-" + "-" * (w))

    for expr in test_list:
        result = check_brackets(expr)
        print(f"{expr:<{w}} | {result}")
    print("")


if __name__ == "__main__":
    main()
