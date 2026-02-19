class Book:
    def __init__(self, title, genre=None, author=None, is_borrowed=False):
        self.title = title
        self.genre = genre
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        if self.is_borrowed:
            print("Книга уже выдана!")
        else:
            self.is_borrowed = True

    def return_back(self):
        if not self.is_borrowed:
            print("Книга не выдана!")
        else:
            self.is_borrowed = False

    def __str__(self):
        status = "Выдана" if self.is_borrowed else "В наличии"
        return f"{self.title} ({self.genre}) — {status}"
class Book:
    def __init__(self, title, genre=None, author=None, is_borrowed=False):
        self.title = title
        self.genre = genre
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        if self.is_borrowed:
            print("Книга уже выдана!")
        else:

            