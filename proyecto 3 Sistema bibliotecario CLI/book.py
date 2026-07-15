class Book:
    _id_counter = 1

    def __init__(self, title, author, release_date, copies, available_copies):
        self.id = Book._id_counter
        Book._id_counter += 1
        self.title = title
        self.author = author
        self.release_date = release_date
        self.copies = copies
        self.available_copies = available_copies

    def Book_dict(self):
        result_dict = {}
        result_dict["id"] = self.id
        result_dict["title"] = self.title
        result_dict["author"] = self.author
        result_dict["release_date"] = self.release_date
        result_dict["copies"] = self.copies
        result_dict["available_copies"] = self.available_copies
        return result_dict
