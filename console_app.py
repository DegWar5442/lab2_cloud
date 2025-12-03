import json
from summarizer_core import TextSummarizer, show_examples, get_example_by_key


def print_header():
    """Друкує заголовок програми"""
    print("\n" + "=" * 70)
    print(" " * 15 + "HuggingFace Text Summarizer")
    print(" " * 20 + "Console Application")
    print("=" * 70)


def get_api_key():
    """Запитує та перевіряє API ключ"""
    print("\nОтримання API ключа:")
    print("   1. Зайдіть на https://huggingface.co/settings/tokens")
    print("   2. Створіть новий токен")
    print("   3. Скопіюйте його сюди\n")

    api_key = input("Введіть ваш HuggingFace API ключ: ").strip()

    if not api_key:
        print("API ключ не введено!")
        return None

    if len(api_key) < 20:
        print("Увага: ключ виглядає підозріло коротким")

    return api_key


def get_text_input():
    """Отримує текст від користувача"""
    print("\n" + "-" * 70)
    print("ВИБІР РЕЖИМУ:")
    print("-" * 70)
    print("1. Обрати приклад тексту (англійською)")
    print("2. Ввести свій текст вручну")
    print("3. Вихід")

    choice = input("\nВаш вибір (1-3): ").strip()

    if choice == "1":
        show_examples()
        example_choice = input("\nОберіть номер прикладу (1-4): ").strip()
        text = get_example_by_key(example_choice)

        if text:
            print(f"\nОбрано приклад #{example_choice}")
            print(f"Попередній перегляд (перші 200 символів):")
            print("-" * 70)
            print(text[:200] + "...")
            print("-" * 70)
            return text
        else:
            print("Невірний номер прикладу")
            return None

    elif choice == "2":
        print("\nВведіть або вставте текст (для завершення введіть порожній рядок):")
        print("-" * 70)
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        text = " ".join(lines)
        return text if text.strip() else None

    elif choice == "3":
        return "EXIT"

    else:
        print("Невірний вибір")
        return None


def display_results(original_text, summary):
    """Виводить результати узагальнення"""
    print("\n" + "=" * 70)
    print("РЕЗУЛЬТАТ УЗАГАЛЬНЕННЯ:")
    print("=" * 70)
    print(summary)
    print("=" * 70)

    # Статистика
    original_len = len(original_text)
    summary_len = len(summary)
    compression = round((1 - summary_len/original_len) * 100, 1)

    print("\nСТАТИСТИКА:")
    print(f"   • Оригінал:    {original_len} символів")
    print(f"   • Резюме:      {summary_len} символів")
    print(f"   • Стиснення:   {compression}%")
    print(f"   • Коефіцієнт:  1:{round(original_len/summary_len, 1)}")
    print()


def main():
    """Головна функція програми"""
    print_header()

    # Отримання API ключа
    api_key = get_api_key()
    if not api_key:
        return

    # Ініціалізація summarizer
    summarizer = TextSummarizer(api_key)
    print("\nПідключення до API встановлено!")

    # Головний цикл
    while True:
        text = get_text_input()

        if text == "EXIT":
            print("\nДо побачення!")
            break

        if not text:
            print("\nТекст не введено. Спробуйте ще раз.")
            continue

        print(f"\nДовжина тексту: {len(text)} символів")

        # Узагальнення
        summary = summarizer.summarize(text)

        # Виведення результатів
        display_results(text, summary)

        # Продовження?
        continue_choice = input("Бажаєте узагальнити інший текст? (y/n): ").strip().lower()
        if continue_choice != 'y':
            print("\nДякуємо за використання!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограму перервано користувачем")
    except Exception as e:
        print(f"\nКритична помилка: {e}")