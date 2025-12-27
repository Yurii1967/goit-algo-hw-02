# Імитація прийому та обробки заявок
from queue import Queue
import time
import random


# Створення черги заявок
request_queue = Queue()
request_id = 0


def generate_request():
    """Генерує нову заявку та додає її до черги"""
    global request_id
    request_id += 1
    request = f"Request #{request_id}"
    request_queue.put(request)
    print(f"Створено: {request}")


def process_request():
    """Обробляє заявку з черги"""
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Обробляється: {request}")
        time.sleep(1)  # імітація часу обробки
    else:
        print("Черга порожня. Немає заявок для обробки.")


def main():
    print("Система обробки заявок запущена (Ctrl+C для виходу)\n")

    try:
        while True:
            # випадково генеруємо заявку
            if random.choice([True, False]):
                generate_request()

            # обробляємо заявку
            process_request()

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nРоботу системи завершено.")


if __name__ == "__main__":
    main()
