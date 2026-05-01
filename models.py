import random


class Account:
    data = []

    def __init__(self, name, email, address, phone_number):
        self.id = None
        self.name = name
        self.email = email
        self.address = address
        self.phone_number = phone_number

    def create(self):
        self.id = random.randint(1, 10000)
        Account.data.append(self)

    @classmethod
    def all(cls):
        return cls.data

    @classmethod
    def find(cls, account_id):
        for account in cls.data:
            if account.id == account_id:
                return account
        return None
