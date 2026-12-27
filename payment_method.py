
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPIPayment(Payment):
    def pay(self, amount):
        print(f"Payment of {amount} completed through UPI")


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Payment of {amount} completed through Card")


class PayPalPayment(Payment):
    def pay(self, amount):
        print(f"Payment of {amount} completed through PayPal")


def process_payment(payment, amount):
    payment.pay(amount)


p1 = UPIPayment()
p2 = CardPayment()
p3 = PayPalPayment()

process_payment(p1, 1000)
process_payment(p2, 2000)
process_payment(p3, 3000)
