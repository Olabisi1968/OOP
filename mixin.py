class Loggable_mixin:
    def log(self,message):
        print(f"log: {message}")

class User(Loggable_mixin):
    def __init__(self,username):
        self.username = username
    def login(self):
        self.log(f"{self.username} Logged in ")

user1 = User('Raman')
user1.login()