class Book:

    def __init__(self, title, author, publisher, page_count, price):
        self.title = title
        self.author = author
        self.publisher = publisher
        self.page_count = page_count
        self.price = price

    def __str__(self):
        return (f"Title: {self.title} \n"
                f"Author: {self.author} \n"
                f"Publisher: {self.publisher} \n"
                f"Page Count: {self.page_count} \n"
                f"Price: £{self.price:.2f}")

#method 1: read in file
#method 2: print out books
#method 3: add another book

def return_books():

    books_file = open("books.txt","r")
    book_list = []

    for each_book in books_file:

        if each_book.startswith("#"):
            continue

        book_info = each_book.strip().split(",")
        title = book_info[0]
        author = book_info[1]
        publisher = book_info[2]
        page_count = int(book_info[3])
        price = float(book_info[4])
        book_instance = Book(title, author, publisher, page_count, price)
        book_list.append(book_instance)
    books_file.close()
    return book_list

def print_books(book_list):

    for each_book in book_list:
        print(each_book.__str__())
        print("--------------------")

def add_book():
    print("Please enter the following details for the new book:")
    title = input("Title: ")
    author = input("Author: ")
    publisher = input("Publisher: ")
    page_count = int(input("Page Count: "))
    price = float(input("Price: £"))
    completed_book = title + "," + author + "," + publisher + "," + str(page_count) + "," + str(price)
    books_file = open("books.txt","a")
    books_file.write("\n" + completed_book)
    books_file.close()

class EBook(Book):

    def __init__(self, title, author, publisher, page_count, price, file_size, format):
        super().__init__(title, author, publisher, page_count, price)
        self.file_size = file_size
        self.format = format

    def __str__(self):
        base_str = super().__str__()
        return (f"{base_str} \n"
                f"File Size: {self.file_size} MB \n"
                f"Format: {self.format}")

def add_ebooks():
    ebooks = []
    user_not_completed = True

    while user_not_completed:
        print("Please enter the details for the new eBook:")
        title = input("Title: ")
        author = input("Author: ")
        publisher = input("Publisher: ")
        page_count = int(input("Page Count: "))
        price = float(input("Price: £"))
        file_size = float(input("File Size (in MB): "))
        format = input("Format (e.g., PDF, EPUB): ")
        new_ebook = EBook(title, author, publisher, page_count, price, file_size, format)
        ebooks.append(new_ebook)

        print("eBook added successfully!")
        question = input("Would you like to continue? (y/n): ")
        if question == "n":
            user_not_completed = False

    for each_book in ebooks:
        print(each_book.__str__())
        print("--------------------")

add_ebooks()
