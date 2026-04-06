class Product:
    def __init__(self, price):
        self.set_price(price)

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price < 0:
            print("Lỗi: price không được < 0")
        else:
            self.__price = price

p = Product(100)
print("Giá:", p.get_price())

p.set_price(-50)  # test lỗi