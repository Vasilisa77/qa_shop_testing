import pytest

from models import Product, Cart

class TestProducts:
    """
    Тестовый класс для "Product".
    """
    def test_product_check_quantity(self):
        # TODO напишите тесты на проверку количества товара на складе
        product = Product("book", 100, "description", 10)
        assert product.check_quantity(5) is True
        assert product.check_quantity(10) is True
        assert product.check_quantity(15) is False

    def test_product_buy(self):
        # TODO напишите тесты на покупку товара
        product = Product("book", 100, "description", 10)
        product.buy(5)
        assert product.quantity == 5

        with pytest.raises(ValueError):
            product.buy(10)

class TestCart:
    """
    Тестовый класс для "Cart".
    """

    @pytest.fixture
    def cart(self):
        return Cart()

    @pytest.fixture
    def book(self):
        return Product("book", 100, "description", 10)

    @pytest.fixture
    def pen(self):
        return Product("pen", 50, "description", 20)

    def test_add_product(self, cart, book, pen):
        # TODO напишите тесты на добавление товара в корзину
        cart.add_product(book, 5)
        assert cart.products[book] == 5
        cart.add_product(pen, 2)
        assert cart.products[pen] == 2
        cart.add_product(book, 3) # Добавляем существующий товар
        assert cart.products[book] == 8

    def test_remove_product(self, cart, book, pen):
        # TODO напишите тесты на удаление товара из корзины
        cart.add_product(book, 10)
        cart.add_product(pen, 5)

        cart.remove_product(book, 3)
        assert cart.products[book] == 7

        cart.remove_product(pen) # Удаление без указания количества
        assert pen not in cart.products

        cart.remove_product(book, 7) # Удаление всего количества
        assert book not in cart.products

    def test_clear_cart(self, cart, book, pen):
        # TODO напишите тесты на очистку корзины
        cart.add_product(book, 10)
        cart.add_product(pen, 5)
        cart.clear()
        assert not cart.products # Проверяем, что словарь пуст

    def test_get_total_price(self, cart, book, pen):
        # TODO напишите тесты на получение общей стоимости
        cart.add_product(book, 2)
        cart.add_product(pen, 3)
        assert cart.get_total_price() == (100 * 2) + (50 * 3)

    def test_buy_products(self, cart, book, pen):
        # TODO напишите тесты на покупку товаров
        initial_book_quantity = book.quantity # 10
        initial_pen_quantity = pen.quantity # 20

        cart.add_product(book, 3)
        cart.add_product(pen, 2)

        cart.buy()

        assert book.quantity == initial_book_quantity - 3 # 7
        assert pen.quantity == initial_pen_quantity - 2 # 18
        assert not cart.products # Корзина должна быть пустой

    def test_buy_products_more_than_available(self, cart, book):
        # TODO напишите тесты на проверку количества товара при покупке
        cart.add_product(book, 15) # Пытаемся купить 15, а на складе 10

        with pytest.raises(ValueError):
            cart.buy()

        assert book.quantity == 10 # Количество книги не должно измениться
        assert cart.products[book] == 15 #
        

        