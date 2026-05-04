class InvalidPINError(Exception):
    pass
class AccountBlockedError(Exception):
    pass
class ATM:
    def create_account(self):
        self.uppername=input("Enter username:")
        self.pin=input("Set your PIN:")
        self.balance=float(input("Enter initial balance:"))
        self.attempts=0
    def verify_pin(self,entered_pin):
        if self.attempts >=3:
            raise AccountBlockedError("Account blocked")
        if entered_pin !=self.pin:
            self.attempts+=1
            raise InvalidPINError("Incorrect PIN")
        print("PIN verified successfully")
        self.attempts=0
        return True
    def withdraw(self,amount):
        try:
            if self.attempts >=3:
                raise AccountBlockedError("Account Blocked")
            if amount >self.balance:
                raise Exception("Insufficient Balance")
            self.balance-=amount
            print("Withdrawal successful")
            print("Remaining Balance:",self.balance)
        except AccountBlockedError:
            print("AccountBlockedError")
        except Exception as e:
            print(e)
atm=ATM()
atm.create_account()
while True:
    try:
        pin=input("Enter PIN:")
        if atm.verify_pin(pin):
            break
    except InvalidPINError:
        print("Invalid PIN Error")
    except AccountBlockedError:
        print("AccountBlockedError")
        break
if atm.attempts <3:
    amount = float(input("Enter amount to withdraw:"))
    atm.withdraw(amount)