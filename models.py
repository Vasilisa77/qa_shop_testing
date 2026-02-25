class Product:
    def __init__(self, name: str, price: float, description: str, quantity: int):
        self.name = name
        self.price = price
        self.description = description
        self.quantity = quantity

    def check_quantity(self, quantity) -> bool:
        # Проверяем, хватает ли товара на складе
        return self.quantity >= quantity

    def buy(self, quantity):
        # Если хватает — уменьшаем склад, если нет — ругаемся
        if self.check_quantity(quantity):
            self.quantity -= quantity
        else:
            raise ValueError("Товара на складе недостаточно!")

    def __hash__(self):
        return hash(self.name + self.description)

class Cart:
    def __init__(self):
        # Словарь: {Product: quantity}
        self.products: dict[Product, int] = {}

    def add_product(self, product: Product, buy_quantity=1):
        # Если товар уже в корзине — увеличиваем количество, если нет — добавляем
        if product in self.products:
            self.products[product] += buy_quantity
        else:
            self.products[product] = buy_quantity

    def remove_product(self, product: Product, remove_quantity=None):
        # Если remove_quantity не передан или больше, чем есть в корзине — удаляем товар совсем
        if product not in self.products:
            return

        if remove_quantity is None or remove_quantity >= self.products[product]:
            del self.products[product]
        else:
            self.products[product] -= remove_quantity

    def clear(self):
        self.products.clear()

    def get_total_price(self) -> float:
        total = 0
        for product, quantity in self.products.items():
            total += product.price * quantity
        return total

    def buy(self):
        # Для каждого товара в корзине вызываем метод buy у продукта
        for product, quantity in self.products.items():
            product.buy(quantity)
        self.clear() # После покупки очищаем корзину
        
