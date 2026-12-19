from abc import ABC, abstractmethod
class PaymentSystem(ABC):
    @abstractmethod
    def pay(self, amount:float):
        pass
    @abstractmethod
    def refund(self, amount:float):
        pass
class CreditPaymentSystem(PaymentSystem):
    def pay(self, amount:float):
        print(f'оплата картой на сумму {amount}')
    def refund(self, amount:float):
        print(f'возрат на карту сумму {amount}')
class PayPalPayment(PaymentSystem):
    def pay(self, amount:float):
        print(f'оплата через пей пал на сумму {amount}')
    def refund(self, amount:float):
        print(f'возврат через пей пал на сумму {amount}')
try:
    ps = PaymentSystem()
except TypeError as exc:
    print(f'нельзя создать экземпляр системы',exc)
card = CreditPaymentSystem()
paypal = PayPalPayment()
card.pay(1000)
paypal.refund(250)