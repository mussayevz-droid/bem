# from abc import ABC, abstractmethod

# class Payment(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass

#     @abstractmethod
#     def refund(self, amount):
#         pass


# class CreditCardPayment(Payment):
#     def __init__(self, card_number):
#         self.card_number = card_number

#     def pay(self, amount):
#         print(f"✅ Оплата {amount}₽ выполнена с кредитной карты {self.card_number[-4:]}")

#     def refund(self, amount):
#         print(f"↩ Возврат {amount}₽ на кредитную карту {self.card_number[-4:]}")


# class CryptoPayment(Payment):
#     def __init__(self, wallet_address):
#         self.wallet_address = wallet_address

#     def pay(self, amount):
#         print(f"💰 Оплата {amount}₽ выполнена с криптокошелька {self.wallet_address[:6]}...")

#     def refund(self, amount):
#         print(f"🔁 Возврат {amount}₽ на криптокошелёк {self.wallet_address[:6]}...")


# if __name__ == "__main__":
#     payments = [
#         CreditCardPayment("1234-5678-9876-5432"),
#         CryptoPayment("0xA1B2C3D4E5F6G7H8I9J0")
#     ]

#     for method in payments:
#         method.pay(1500)
#         method.refund(500)


# from abc import ABC, abstractmethod

# class Course(ABC):
#     @abstractmethod
#     def start(self):
#         pass

#     @abstractmethod
#     def get_materials(self):
#         pass

#     @abstractmethod
#     def end(self):
#         pass


# class PythonCourse(Course):
#     def start(self):
#         print("🚀 Курс по Python начался!")

#     def get_materials(self):
#         return ["Введение в Python", "Работа с функциями", "ООП в Python"]

#     def end(self):
#         print("🏁 Курс по Python завершён!")


# class MathCourse(Course):
#     def start(self):
#         print("📘 Курс по математике начался!")

#     def get_materials(self):
#         return ["Алгебра", "Геометрия", "Тригонометрия"]

#     def end(self):
#         print("🏁 Курс по математике завершён!")


# if __name__ == "__main__":
#     courses = [PythonCourse(), MathCourse()]

#     for course in courses:
#         course.start()
#         print("Материалы:", course.get_materials())
#         course.end()
#         print()


# from abc import ABC, abstractmethod

# class Delivery(ABC):
#     @abstractmethod
#     def calculate_cost(self, distance):
#         pass

#     @abstractmethod
#     def deliver(self):
#         pass


# class AirDelivery(Delivery):
#     def calculate_cost(self, distance):
#         return distance * 10.5

#     def deliver(self):
#         print("✈ Доставка по воздуху выполнена.")


# class GroundDelivery(Delivery):
#     def calculate_cost(self, distance):
#         return distance * 4.2

#     def deliver(self):
#         print(" Доставка по земле выполнена.")


# class SeaDelivery(Delivery):
#     def calculate_cost(self, distance):
#         return distance * 6.8

#     def deliver(self):
#         print(" Доставка по морю выполнена.")


# if __name__ == "__main__":
#     deliveries = [AirDelivery(), GroundDelivery(), SeaDelivery()]
#     distance = 1200

#     for method in deliveries:
#         cost = method.calculate_cost(distance)
#         print(f"{method.__class__.__name__}: Стоимость доставки {cost}₽")
#         method.deliver()
#         print()




# class BankAccount:
#     def __init__(self, owner, balance, pin):
#         self.__owner = owner
#         self.__balance = balance
#         self.__pin = pin

#     def deposit(self, amount, pin):
#         if pin != self.__pin:
#             print("❌ Неверный PIN-код.")
#             return
#         if amount <= 0:
#             print("❌ Сумма должна быть положительной.")
#             return
#         self.__balance += amount
#         print(f"💰 На счёт зачислено {amount}₽. Текущий баланс: {self.__balance}₽")

#     def withdraw(self, amount, pin):
#         if pin != self.__pin:
#             print("❌ Неверный PIN-код.")
#             return
#         if amount <= 0:
#             print("❌ Сумма должна быть положительной.")
#             return
#         if amount > self.__balance:
#             print("❌ Недостаточно средств.")
#             return
#         self.__balance -= amount
#         print(f"🏧 Со счёта снято {amount}₽. Остаток: {self.__balance}₽")

#     def change_pin(self, old_pin, new_pin):
#         if old_pin != self.__pin:
#             print("❌ Старый PIN введён неверно.")
#             return
#         if not isinstance(new_pin, int) or len(str(new_pin)) != 4:
#             print("❌ Новый PIN должен состоять из 4 цифр.")
#             return
#         self.__pin = new_pin
#         print("✅ PIN-код успешно изменён.")


# if __name__ == "__main__":
#     acc = BankAccount("Иван", 10000, 1234)
#     acc.deposit(2000, 1234)
#     acc.withdraw(1500, 1234)
#     acc.change_pin(1234, 4321)
#     acc.withdraw(500, 4321)




# class UserProfile:
#     def __init__(self, email, password):
#         self.__email = email
#         self.__password = password
#         self._status = "Бесплатный"

#     def login(self, email, password):
#         if email == self.__email and password == self.__password:
#             print("✅ Вход выполнен успешно.")
#             return True
#         else:
#             print("❌ Неверный email или пароль. Доступ запрещён.")
#             return False

#     def upgrade_to_premium(self):
#         if self._status == "Премиум":
#             print("⚠ Пользователь уже имеет Премиум-статус.")
#         else:
#             self._status = "Премиум"
#             print("🌟 Аккаунт обновлён до Премиум-статуса.")

#     def get_info(self):
#         return {
#             "Email": self.__email,
#             "Статус": self._status
#         }


# if __name__ == "__main__":
#     user = UserProfile("test@example.com", "qwerty123")

#     if user.login("test@example.com", "qwerty123"):
#         print(user.get_info())
#         user.upgrade_to_premium()
#         print(user.get_info())

#     print()
#     user.login("wrong@mail.com", "wrongpass")


# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#         self.__discount = 0

#     def get_price(self):
#         if self.__discount > 0:
#             discounted_price = self.price * (1 - self.__discount / 100)
#             return round(discounted_price, 2)
#         return self.price

#     def set_discount(self, discount, is_admin=False):
#         if not is_admin:
#             print("❌ У вас нет прав для установки скидки.")
#             return
#         if not (0 <= discount <= 100):
#             print("❌ Некорректное значение скидки.")
#             return
#         self.__discount = discount
#         print(f"✅ Установлена скидка {discount}% на товар '{self.name}'.")


# if __name__ == "__main__":
#     p1 = Product("Ноутбук", 80000)
#     print(f"Цена без скидки: {p1.get_price()}₽")

#     p1.set_discount(15, is_admin=False)
#     p1.set_discount(15, is_admin=True)

#     print(f"Цена со скидкой: {p1.get_price()}₽")



# class TextFile:
#     def __init__(self, name):
#         self.name = name

#     def open(self):
#         print(f"📄 Открыт текстовый файл: {self.name}")


# class ImageFile:
#     def __init__(self, name):
#         self.name = name

#     def open(self):
#         print(f"🖼️ Открыто изображение: {self.name}")


# class AudioFile:
#     def __init__(self, name):
#         self.name = name

#     def open(self):
#         print(f"🎵 Воспроизводится аудиофайл: {self.name}")


# def open_all(files):
#     for file in files:
#         file.open()


# if __name__ == "__main__":
#     files = [
#         TextFile("document.txt"),
#         ImageFile("photo.png"),
#         AudioFile("song.mp3")
#     ]
#     open_all(files)





# class Student:
#     def __init__(self, name):
#         self.name = name

#     def access_portal(self):
#         print(f"🎓 {self.name}: доступ к просмотру расписания и своих оценок.")


# class Teacher:
#     def __init__(self, name):
#         self.name = name

#     def access_portal(self):
#         print(f"👨‍🏫 {self.name}: доступ к выставлению оценок и материалам курса.")


# class Administrator:
#     def __init__(self, name):
#         self.name = name

#     def access_portal(self):
#         print(f"🛠️ {self.name}: полный доступ — управление пользователями и настройками системы.")


# if __name__ == "__main__":
#     users = [
#         Student("Алексей"),
#         Teacher("Екатерина"),
#         Administrator("Сергей")
#     ]

#     for user in users:
#         user.access_portal()
