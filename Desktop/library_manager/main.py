from db.queries import create_book, get_books, borrow_book, return_book

while True:
    print("Добавить книгу. Показать книгу. Выдать книгу. Вернуть книгу. Выход")
    choice = input("Выбери: ")

    if choice == "0":
        break
    elif choice == "1":
        title = input("Название книги: ")
        create_book((title), "жанр", "автор")
    elif choice == "2":
        for i in get_books():
            status = "Выдана" if i[4] else "В наличии"
            print(f"[{i[0]}] {i[1]} — {status}")
    elif choice == "3":
        book_id = int(input("ID книги для выдачи: "))
        borrow_book(book_id)
        print("Книга выдана")
    elif choice == "4":
        book_id = int(input("ID книги для возврата: "))
        return_book(book_id)
        print("Книга возвращена") 
