from models.exceptions import ValidationError, BusinessLogicError
from models.product import Product

class Order:
    def __init__(self, user, products=None):
        self.user = user
        self.products = products if products is not None else []
        
    
    def add_product(self, product):
        """Добавление товарара"""
        if not isinstance(product, Product):
            raise ValidationError("Можно добавлять только объекты класса Product")
        self.products.append(product)
        return f"Товар '{product.name}' добавлен в заказ"
        
        
    def calculate_total(self):
        """Общая стоимость заказа"""
        total = 0
        for product in self.products:
            total += product.get_total_price()
        return total
    
    def __str__(self):
        return f"Заказ от пользователя {self.user} на сумму {self.calculate_total()} руб."
    
    def sort_products_by_price(self):
        """Сортировка товаров по цене"""
        return sorted(self.products)