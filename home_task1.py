import queue
import time
import random


# Генерує унікальний індекс.
def generate_index() -> callable:
    index: int = random.randint(1, 100)

    def get_index():
        nonlocal index
        index += random.randint(1, 100)
        return index

    return get_index


# Генерує нову заявку з унікальним номером та додає її до черги.
def generate_request(request_queue: queue, genrator_id: callable):
    request_id = genrator_id()
    request_data = f"Заявка #{request_id}"
    request_queue.put(request_data)
    print(f"|+| Отримано нову заявку: {request_data}")


# Обробляє заявку: видаляє її з черги, якщо черга не пуста.
def process_request(request_queue: queue):
    if not request_queue.empty():
        current_request = request_queue.get()
        print(f"|*| Обробляється {current_request}...")
        time.sleep(1)
        print(f"|-| {current_request} успішно оброблена.")
    else:
        print("|!!!| Черга пуста. Очікування нових заявок...")


def main():
    # Створюємо чергу
    request_queue = queue.Queue()
    generator_id = generate_index()

    print("--- Імітація ---")
    print("Ctrl+C для виходу.\n")

    try:
        while True:
            # Імітуємо потік: іноді заявки надходять швидше, ніж обробляються
            # Випадковий вибір: створити заявку чи обробити
            if random.random() > 0.5:
                generate_request(request_queue, generator_id)
            else:
                process_request(request_queue)

            # Пауза між циклами, щоб не перевантажувати консоль
            time.sleep(0.75)
            print("-" * 50)

    except KeyboardInterrupt:
        print("\nРоботу програми завершено користувачем.")


if __name__ == "__main__":
    main()
