class Book:
    library_name = "Am Neumarkt Stadt-Bib"

    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    @classmethod
    # "The-Hobbit-Tolkien" -> "The Hobbit Tolkien" -> ["The Hobbit" ,"Tolkien"]
    def from_string(cls, book_str):
        title, author = book_str.replace("-"," ").rsplit(" ",1)
        return cls(title,author)
    
    @staticmethod
    def is_valid_isbn(isbn):
        return len(isbn) == 13 and isbn.isdigit()

class DigitalBook(Book):
    pass

b1 = Book("1984","George Orwell")


b2 = Book.from_string("The-Hobbit-Vol.2-Tolkien")
print(f"Title: { b2.title}, Author: {b2.author}")


print(f"Is Valid? {Book.is_valid_isbn('9786784501653')}")
print(f"Is Valid? {Book.is_valid_isbn('97867845016503')}")

print("-"*30)

db1 = DigitalBook("1984","George Orwell")

db2 = DigitalBook.from_string("The-Hobbit-Vol.3-Tolkien")
print(f"Title: { db2.title}, Author: {db2.author}")

print(f"Is Valid? {DigitalBook.is_valid_isbn('9786784501653')}")