class User:
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

    def  login(self):
        print(f"{self.username} tizimga kirdi")


class Admin(User):
    def __init__(self, username, password, email, role, permission):
        super().__init__(username, password, email)
        self.role = role
        self.permission = permission

    def login(self):
        super().login()
        print(f"Role: {self.role}")

a1 = Admin("qwerty", 123456, "qwerty12@gmail.com", "ewdcx", "ruxsat")
a1.login()
