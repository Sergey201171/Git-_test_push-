from models.exceptions import ValidationError
from models.exceptions import BusinessLogicError

class Product:
    def __init__(self, name, price, quantity, user=None):
        self.name = name
        self.quantity = quantity
        self.user = user
        self.set_price(price)

    # Валидация цены
    def set_price(self, price):
        """Валидация price"""
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной")
        self.price = price
        
    def get_total_price(self):
        """Возвращает общую стоимость товара"""
        return self.price * self.quantity
    
    def check_stock(self, quantity):
        """Проверка количества товара на складе"""
        if quantity > self.quantity:
            raise BusinessLogicError(
                f"Недостаточно товара на складе: нужно {quantity}, на складе {self.quantity}"
            )
        return True
    
    def update_stock(self, quantity):
        """Обновление количества товара на складе (списание)"""
        if quantity < 0:
            raise BusinessLogicError("Количество для списания не может быть отрицательным")
        
        if quantity > self.quantity:
            raise BusinessLogicError(
                f"Невозможно списать {quantity} ед. товара '{self.name}': "
                f"на складе только {self.quantity} ед."
            )
        
        self.quantity -= quantity
        return self.quantity
    
    def __str__(self):
        """Возвращает пользовательскую строку"""
        return f"Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}"
    
    def __repr__(self):
        """Возвращает техническую строку"""
        return f"Product('{self.name}', {self.price}, {self.quantity})"
    
    def __lt__(self, other):
        """Сравнивает товары по цене"""
        if not isinstance(other, Product):
            raise ValidationError("Можно сравнивать только объекты класса Product")
        return self.price < other.price
    
    def __eq__(self, other):
        """Сравнивает товары по имени и цене"""
        if not isinstance(other, Product):
            raise ValidationError("Можно сравнивать только объекты класса Product")
        return self.name == other.name and self.price == other.price
    
# тоже коммит  