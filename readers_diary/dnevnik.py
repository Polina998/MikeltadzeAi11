
print("--------------------------------------------------------------------------------------------------------------------------------------")
print("==============================================ЧИТАТЕЛЬСКИЙ ДНЕВНИК====================================================================")
print("--------------------------------------------------------------------------------------------------------------------------------------")

def show_menu():
    print("\n1 - Добавить книгу")
    print("2 - Показать книги")
    print("3 - Последние 5 книг")
    print("4 - Изменить книгу")
    print("5 - Найти книгу")
    print("6 - Статистика")
    print("0 - Выход")


def add_book(books):
        name = input("Название книги: ").strip()
        if name == "":
            print('пустое название!')
        else:
            books.append(name)
            print("КНИГА ДОБАВЛЕНА")
            
def show_books(books):
        for book in books:
            print(book)

def last_five_books(books):
        for book in books[-5:]:
            print(book)
            
def edit_book(books):
        number = int(input("Номер книги: "))
        if 0 < number <= len(books):
            books[number - 1] = input("Новое название: ")
            print("Книга изменена")
        else:
            print("Такой книги не существует")

def find_book(books):
    word = input("Введи слово для поиска: ").lower()
    for book in books:
        if word in book.lower():
            print(book)

def statistics(books):
    print('Всего книг:', len(books))
    if len(books) > 0:
        print("Первая книга:", books[0])
        print("Последняя книга:", books[-1])

def main():
    print("--------------------------------------------------------------------------------------------------------------------------------------")
    print("==============================================ЧИТАТЕЛЬСКИЙ ДНЕВНИК====================================================================")
    print("--------------------------------------------------------------------------------------------------------------------------------------")

books = []

while True:
    show_menu()
    option = input('Выберите пункт:')

    if option == "0":
        print("ВЫход")
    elif option == '1':
        add_book(books)
    elif option == '2':
        show_books(books)
    elif option == '3':
        last_five_books(books)
    elif option == '4':
        edit_book(books)
    elif option == '5':
        find_book(books)
    elif option == '6':
        statistics(books)
    else:
        print('Невыерный пункт')

main()
