class Payment:
    def __init__(self, amount):
        self.amount = amount
        self.balance = 0
        
    def process_payment(self):
        """Общая логика проверки баланса и списания"""
        if self.balance >= self.amount:
            self.balance -= self.amount
            # Что вернуть - решает дочерний класс
            return self.get_success_message()
        else:
            return "Недостаточно средств. Доступно: {self.balance} руб."    
        
    """Метод для сообщения об успешной оплате"""
    def get_success_message(self):
        raise NotImplementedError("Метод должен быть переопределен")
    
    def info_balance(self):
        """Возвращает текущий баланс"""
        return f"Баланс: {self.balance} руб."
    
    def deposit(self, amount):
        """Пополнение баланса"""
        self.balance += amount
        return f"Пополнение баланса: {amount} руб. Текущий баланс: {self.balance} руб."
        
    

class CardPayment(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.__card_number = card_number
        
    """Сообщение об успешной оплате картой"""
    def get_success_message(self):
        return f"Оплата картой {self.__card_number[-4:]}: {self.amount} руб."
        
    
    
class PayPalPayment(Payment):
    def __init__(self, amount, email):
        super().__init__(amount)
        self.__email = email
        
    """Сообщение об успешной оплате PayPal"""
    def get_success_message(self):
        return f"Оплата PayPal ({self._email}): {self.amount} руб."