class Book:
    def __init__(self, title, author):
        self.title=title
        self.author=author
        selfis_borrowed=False

    def borrow(self):
        self.is_borrowed=True
        print(f"Confirmation: You have successfully borrowed'{self.title}'.")

    def return_book(self):
        self.is_borrowed=False
        print(f"Confirmation: You have successfully returned'{self.title}'.")

book1=Book("The Great Gatsby", "F. Scott Fitzgerald")
book2=Book("1984","George Orwell")
book3=Book("How TO Kill A Mockingbird","Harper Lee")

print("---Borrowing Demonstration--")
book1.borrow()
book2.borrow()
book3.borrow()

print("\n---Returning Demonstration---")
book1.return_book()
book2.return_book()
book3.return_book()