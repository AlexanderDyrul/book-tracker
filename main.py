import json
import os
from datetime import datetime

DATA_FILE = "books.json"

def load_books():
    """Загрузка книг из JSON-файла"""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_books(books):
    """Сохранение книг в JSON-файл"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

def is_duplicate(books, author, title):
    """Проверка на дубликаты книг"""
    for book in books:
        if book["author"].lower() == author.lower() and book["title"].lower() == title.lower():
            return True
    return False

def add_book(books):
    """Добавление новой книги"""
    print("\n--- Добавление книги ---")
    author = input("Введите автора: ").strip()
    if not author:
        print("Ошибка: автор не может быть пустым")
        return
    
    title = input("Введите название: ").strip()
    if not title:
        print("Ошибка: название не может быть пустым")
        return
    
    # Проверка на дубликаты
    if is_duplicate(books, author, title):
        print("Ошибка: такая книга уже есть в списке!")
        return
    
    try:
        rating = int(input("Введите оценку (1-5): "))
        if rating < 1 or rating > 5:
            print("Ошибка: оценка должна быть от 1 до 5")
            return
    except ValueError:
        print("Ошибка: введите целое число")
        return
    
    date = input("Введите дату прочтения (ГГГГ-ММ-ДД) или Enter для сегодняшней: ")
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    book = {
        "author": author,
        "title": title,
        "rating": rating,
        "date": date
    }
    books.append(book)
    save_books(books)
    print(f"Книга \"{title}\" успешно добавлена!")

def show_all_books(books):
    """Показать все книги"""
    print("\n--- Список всех книг ---")
    if not books:
        print("Список книг пуст")
        return
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['author']} - \"{book['title']}\"")
        print(f"   Оценка: {book['rating']}/5, Дата: {book['date']}")

def show_average_rating(books):
    """Показать среднюю оценку"""
    if not books:
        print("\nНет книг для расчёта")
        return
    total = sum(book["rating"] for book in books)
    average = total / len(books)
    print(f"\nСредняя оценка: {average:.2f}")

def show_author_stats(books):
    """Статистика по авторам"""
    print("\n--- Статистика по авторам ---")
    if not books:
        print("Нет книг")
        return
    stats = {}
    for book in books:
        author = book["author"]
        stats[author] = stats.get(author, 0) + 1
    for author, count in sorted(stats.items()):
        print(f"{author}: {count} книг(а)")

def delete_book(books):
    """Удаление книги"""
    print("\n--- Удаление книги ---")
    if not books:
        print("Список книг пуст")
        return
    
    print("1. Удалить по номеру")
    print("2. Удалить по автору и названию")
    choice = input("Ваш выбор (1/2): ")
    
    if choice == "1":
        for i, book in enumerate(books, 1):
            print(f"{i}. {book['author']} - {book['title']}")
        try:
            idx = int(input("Номер: ")) - 1
            if 0 <= idx < len(books):
                removed = books.pop(idx)
                save_books(books)
                print(f"Удалено: {removed['title']}")
            else:
                print("Неверный номер")
        except ValueError:
            print("Ошибка")
    elif choice == "2":
        author = input("Автор: ")
        title = input("Название: ")
        for i, book in enumerate(books):
            if book['author'].lower() == author.lower() and book['title'].lower() == title.lower():
                removed = books.pop(i)
                save_books(books)
                print(f"Удалено: {removed['title']}")
                return
        print("Книга не найдена")
    else:
        print("Неверный выбор")

def main():
    """Главный цикл программы"""
    books = load_books()
    
    while True:
        print("\n" + "=" * 40)
        print("📚 ТРЕКЕР ПРОЧИТАННЫХ КНИГ")
        print("=" * 40)
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("5. Удалить книгу")
        print("6. Выход")
        print("-" * 40)
        
        choice = input("Выберите действие (1-6): ").strip()
        
        if choice == "1":
            add_book(books)
        elif choice == "2":
            show_all_books(books)
        elif choice == "3":
            show_average_rating(books)
        elif choice == "4":
            show_author_stats(books)
        elif choice == "5":
            delete_book(books)
        elif choice == "6":
            print("\nДо свидания! 👋")
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()