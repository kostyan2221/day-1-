from taskflow.config import get_banner, is_valid_priority, PRIORITY_LEVELS

def main() -> None:
    print(get_banner())
    print(f"Доступные приоритеты: {PRIORITY_LEVELS}")
    print(f"Проверка приоритета 3 (HIGH): {is_valid_priority(3)}")
    print(f"Проверка приоритета 99: {is_valid_priority(99)}")

if __name__ == "__main__":
    main()
