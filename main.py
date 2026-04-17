from models.product import Product
from models.user import User
from models.order import Order

user = User("Иван Иванов", "ivan@test.com")
laptop = Product("Ноутбук", 50000, 1)
mouse = Product("Мышь", 1500, 2)

order = Order(user, [laptop, mouse])


print(user.get_info())
print(f"Общая стоимость заказа: {order.calculate_total()}")