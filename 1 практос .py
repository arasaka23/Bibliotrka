from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name):
        self._name = name  # Инкапсуляция

    @abstractmethod
    def get_role(self):
        pass

class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self._borrowed_books = []  # Инкапсуляция

    def get_role(self):  # Полиморфизм
        return "User"

class Librarian(Person):
    def get_role(self):  # Полиморфизм
        return "Librarian"

class Book:
    def __init__(self, title, author, status="available"):
        self._title = title
        self._author = author
        self._status = status 

    def get_info(self):
        return f"{self._title} | {self._author} | {self._status}"

    def is_available(self):
        return self._status == "available"

    def borrow(self):
        if self.is_available():
            self._status = "borrowed"
            return True
        return False

    def return_book(self):
        self._status = "available"

    def to_file(self):
        return f"{self._title};{self._author};{self._status}"

class Library:
    def __init__(self):
        self._books = []
        self._users = []

    def load_data(self):
        try:
            with open("books.txt", "r", encoding="utf-8") as f:
                for line in f:
                    title, author, status = line.strip().split(";")
                    self._books.append(Book(title, author, status))
        except FileNotFoundError:
            pass

        try:
            with open("users.txt", "r", encoding="utf-8") as f:
                for line in f:
                    self._users.append(User(line.strip()))
        except FileNotFoundError:
            pass

    def save_data(self):
        with open("books.txt", "w", encoding="utf-8") as f:
            for book in self._books:
                f.write(book.to_file() + "\n")

        with open("users.txt", "w", encoding="utf-8") as f:
            for user in self._users:
                f.write(user._name + "\n")

    def add_book(self, title, author):
        self._books.append(Book(title, author))
        print("Книга добавлена!")

    def remove_book(self, title):
        self._books = [b for b in self._books if b._title != title]
        print("Книга удалена (если существовала).")

    def register_user(self, name):
        self._users.append(User(name))
        print("Пользователь зарегистрирован!")

    def show_users(self):
        print("\nСписок пользователей:")
        if not self._users:
            print("Пользователей нет.")
        for u in self._users:
            print(u._name)

    def show_books(self):
        print("\nСписок книг:")
        if not self._books:
            print("Книг нет.")
        for b in self._books:
            print(b.get_info())

    def show_available_books(self):
        print("\nДоступные книги:")
        found = False
        for b in self._books:
            if b.is_available():
                print(b.get_info())
                found = True
        if not found:
            print("Нет доступных книг.")

    def borrow_book(self, user, title):
        for b in self._books:
            if b._title == title:
                if b.borrow():
                    user._borrowed_books.append(title)
                    print("Книга выдана!")
                else:
                    print("Книга уже выдана!")
                return
        print("Книга не найдена.")

    def return_book(self, user, title):
        for b in self._books:
            if b._title == title:
                b.return_book()
                if title in user._borrowed_books:
                    user._borrowed_books.remove(title)
                print("Книга возвращена.")
                return
        print("Книга не найдена.")

    def show_user_books(self, user):
        print("\nВаши книги:")
        if not user._borrowed_books:
            print("Вы не взяли ни одной книги.")
        for book in user._borrowed_books:
            print(book)

library = Library()
library.load_data()

while True:
    print("\n БИБЛИОТЕКА ")
    print("1 - Библиотекарь")
    print("2 - Пользователь")
    print("0 - Выход")
    role = input("Выберите роль: ")

    if role == "1":
        print("\n--- Меню библиотекаря ---")
        print("1 - Добавить книгу")
        print("2 - Удалить книгу")
        print("3 - Зарегистрировать пользователя")
        print("4 - Показать пользователей")
        print("5 - Показать книги")

        choice = input("Выбор: ")

        if choice == "1":
            t = input("Название книги: ")
            a = input("Автор книги: ")
            library.add_book(t, a)

        elif choice == "2":
            t = input("Название книги для удаления: ")
            library.remove_book(t)

        elif choice == "3":
            name = input("Имя пользователя: ")
            library.register_user(name)

        elif choice == "4":
            library.show_users()

        elif choice == "5":
            library.show_books()

    elif role == "2":
        name = input("\nВведите ваше имя: ")
        current_user = None

        for u in library._users:
            if u._name == name:
                current_user = u
                break

        if not current_user:
            print("Пользователь не найден!")
            continue

        print("\n--- Меню пользователя ---")
        print("1 - Посмотреть доступные книги")
        print("2 - Взять книгу")
        print("3 - Вернуть книгу")
        print("4 - Посмотреть мои книги")

        choice = input("Выбор: ")

        if choice == "1":
            library.show_available_books()

        elif choice == "2":
            t = input("Какую книгу взять: ")
            library.borrow_book(current_user, t)

        elif choice == "3":
            t = input("Какую книгу вернуть: ")
            library.return_book(current_user, t)

        elif choice == "4":
            library.show_user_books(current_user)

    elif role == "0":
        library.save_data()
        print("Данные сохранены. До свидания!")
        break

    else:
        print("Неверный ввод!")
