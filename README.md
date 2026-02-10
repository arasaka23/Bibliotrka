from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name):
        self._name = name

    @abstractmethod
    def get_role(self):
        pass

class Reader(Person):
    def __init__(self, name):
        super().__init__(name)
        self.borrowed = []

    def get_role(self):
        return "Reader"

class Librarian(Person):
    def get_role(self):
        return "Librarian"

class Book:
    def __init__(self, title, author, status="available"):
        self._title = title
        self._author = author
        self._status = status

    def info(self):
        return f"{self._title} | {self._author} | {self._status}"

    def is_free(self):
        return self._status == "available"

    def take(self):
        if self.is_free():
            self._status = "borrowed"
            return True
        return False

    def give_back(self):
        self._status = "available"

    def to_file(self):
        return f"{self._title};{self._author};{self._status}"

class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def load(self):
        try:
            with open("books.txt", "r", encoding="utf-8") as f:
                for line in f:
                    title, author, status = line.strip().split(";")
                    self.books.append(Book(title, author, status))
        except FileNotFoundError:
            pass

        try:
            with open("users.txt", "r", encoding="utf-8") as f:
                for line in f:
                    self.users.append(Reader(line.strip()))
        except FileNotFoundError:
            pass

    def save(self):
        with open("books.txt", "w", encoding="utf-8") as f:
            for book in self.books:
                f.write(book.to_file() + "\n")

        with open("users.txt", "w", encoding="utf-8") as f:
            for user in self.users:
                f.write(user._name + "\n")

    def add_book(self, title, author):
        self.books.append(Book(title, author))
        print("Книга добавлена!")

    def remove_book(self, title):
        self.books = [b for b in self.books if b._title != title]
        print("Книга удалена (если существовала).")

    def add_user(self, name):
        for u in self.users:
            if u._name == name:
                print("Такой пользователь уже есть!")
                return

        self.users.append(Reader(name))
        self.save()   
        print("Пользователь зарегистрирован!")

    def list_users(self):
        print("\nСписок пользователей:")
        if not self.users:
            print("Пользователей нет.")
        for u in self.users:
            print(u._name)

    def list_books(self):
        print("\nСписок книг:")
        if not self.books:
            print("Книг нет.")
        for b in self.books:
            print(b.info())

    def list_available(self):
        print("\nДоступные книги:")
        found = False
        for b in self.books:
            if b.is_free():
                print(b.info())
                found = True
        if not found:
            print("Нет доступных книг.")

    def borrow(self, user, title):
        for b in self.books:
            if b._title == title:
                if b.take():
                    user.borrowed.append(title)
                    print("Книга выдана!")
                else:
                    print("Книга уже выдана!")
                return
        print("Книга не найдена.")

    def return_book(self, user, title):
        for b in self.books:
            if b._title == title:
                b.give_back()
                if title in user.borrowed:
                    user.borrowed.remove(title)
                print("Книга возвращена.")
                return
        print("Книга не найдена.")

    def my_books(self, user):
        print("\nВаши книги:")
        if not user.borrowed:
            print("Вы не взяли ни одной книги.")
        for book in user.borrowed:
            print(book)

library = Library()
library.load()

while True:
    print("\n БИБЛИОТЕКА ")
    print("1 - Библиотекарь")
    print("2 - Читатель")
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
            library.add_user(name)

        elif choice == "4":
            library.list_users()

        elif choice == "5":
            library.list_books()

    elif role == "2":
        name = input("\nВведите ваше имя: ")
        current_user = None

        for u in library.users:
            if u._name == name:
                current_user = u
                break

        if not current_user:
            print("Пользователь не найден!")
            continue

        print("\n--- Меню читателя ---")
        print("1 - Посмотреть доступные книги")
        print("2 - Взять книгу")
        print("3 - Вернуть книгу")
        print("4 - Посмотреть мои книги")

        choice = input("Выбор: ")

        if choice == "1":
            library.list_available()

        elif choice == "2":
            t = input("Какую книгу взять: ")
            library.borrow(current_user, t)

        elif choice == "3":
            t = input("Какую книгу вернуть: ")
            library.return_book(current_user, t)

        elif choice == "4":
            library.my_books(current_user)

    elif role == "0":
        library.save()
        print("Данные сохранены. До свидания!")
        break

    else:
        print("Неверный ввод!")
