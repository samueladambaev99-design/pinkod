class Person:
    def __init__(self, name, email = None):
        self.name = name
        self.email = email

    def __str__(self):
        return self.name

class Athor(Person):
    def __init__(self, name, email = None, bio = None):
        super().__init__(name, email)
        self.bio = bio

class Reader(Person):
    def __init__(self, name, email = None, ticket_number = None):
        super().__init__(name, email)
        self.ticket_number = ticket_number 
