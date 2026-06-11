class AccountLockedError(Exception):
    pass


class LoginSystem:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):
        try:
            if self.__attempts == 0:
                raise AccountLockedError("Account Locked!")

            if password == self.__password:
                print("Login Successful")
            else:
                self.__attempts -= 1
                print("Wrong Password!")
                print("Remaining Attempts:", self.__attempts)

                if self.__attempts == 0:
                    raise AccountLockedError("Account Locked!")

        except AccountLockedError as e:
            print(e)

obj = LoginSystem()

obj.login("abc")
obj.login("123")
obj.login("test")
obj.login("python@123")