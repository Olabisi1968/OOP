# Create a class hierarchy for a simple inventory system.
# Create a base class Product with attributes name, price, and quantity.
# Create a Book subclass inheriting from Product with author and isbn.
# Create an Electronics subclass with brand and warranty_months.
# Use super() in the subclasses' __init__
# Create a static method in Product to check if a quantity value is a positive integer.
# Create a class method in Book to create a new Book instance from a dictionary.

class Product:
    def __init__(self, name, price, quantity):
        if not Product.is_valid_quantity(quantity):
            raise ValueError("Quantity must be a positive integer")

        self.name = name
        self.price = price
        self.quantity = quantity

    @staticmethod
    def is_valid_quantity(quantity):
        return isinstance(quantity, int) and quantity > 0


class Book(Product):
    def __init__(self, name, price, quantity, author, isbn):
        super().__init__(name, price, quantity)
        self.author = author
        self.isbn = isbn

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            price=data["price"],
            quantity=data["quantity"],
            author=data["author"],
            isbn=data["isbn"]
        )


class Electronics(Product):
    def __init__(self, name, price, quantity, brand, warranty_months):
        super().__init__(name, price, quantity)
        self.brand = brand
        self.warranty_months = warranty_months


# --- Demonstration ---

# Create Book using class method
book_data = {
    "name": "Clean Code",
    "price": 29.99,
    "quantity": 10,
    "author": "Robert C. Martin",
    "isbn": "9780132350884"
}

book = Book.from_dict(book_data)

# Create Electronics product
laptop = Electronics("Laptop", 1200.00, 5, "HP", 24)

print(book.name, book.author, book.quantity)
print(laptop.name, laptop.brand, laptop.warranty_months)
