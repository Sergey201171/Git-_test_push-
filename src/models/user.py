from models.exceptions import ValidationError

class User:
    def __init__(self, name, email):
        self.name = name
        self.set_email(email)

    # Валидация email
    def set_email(self, email):
        if "@" not in email:
            raise ValidationError("Неверный формат email")
        self._email = email
        
    def get_email(self):
        return self._email
    
    def get_name(self):
        return self.name

    def get_info(self):
        return F"Пользователь: {self.name}, Email: {self._email}" 
    
    # Валидация email уже есть, добавлять что-то нет необхрдимости
    
    # Вношу еще один коммит, чтобы было ясно что тот базовый код, а этот код ревью, кнад которым я работал и добавил изименения в онсовной код