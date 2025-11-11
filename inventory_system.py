
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        print(f"{self.name} - ₹{self.price} (Stock: {self.quantity})")



class Inventory:
    def __init__(self):
        self.__products = []   # Private attribute (Encapsulation)
        self.__total_earnings = 0

    def add_product(self, name, price, quantity):
        product = Product(name, price, quantity)
        self.__products.append(product)
        print(f"Product '{name}' added successfully!")


    def purchase_product(self, name, quantity):
        for product in self.__products:
            if product.name == name:
                if product.quantity >= quantity:
                    product.quantity -= quantity
                    total_price = product.price * quantity
                    self.__total_earnings += total_price
                    print(f" Purchased {quantity} x {name} for ₹{total_price}")
                    self.update_stock(product)  
                else:
                    print(f" Not enough stock for '{name}'. Only {product.quantity} left.")
                return
        print(f" Product '{name}' not found in inventory!")

    
    def update_stock(self, product):
        print(f" Updated Stock: {product.name} now has {product.quantity} left.")

    def show_stock(self):
        print("\n Available Products:")
        if not self.__products:
            print("No products in inventory.")
        else:
            for product in self.__products:
                product.display_info()

  
    def show_earnings(self):
        print(f"\n Total Earnings: ₹{self.__total_earnings}")



store = Inventory()


store.add_product("Laptop", 50000, 5)
store.add_product("Headphones", 2000, 10)
store.add_product("Mouse", 700, 15)

store.show_stock()


store.purchase_product("Laptop", 2)
store.purchase_product("Mouse", 5)
store.purchase_product("Keyboard", 1)  # Product not found


store.show_stock()
store.show_earnings()
