class Bank_Account:  # Creating class
    def __init__(self, acc_name="", acc_num=0, balance=0):  # using constructor
        self.acc_name = acc_name  # stored account name
        self.acc_num = acc_num  # stored account number
        self.history_list = []  # Create a list of historical transisition
        if balance >= 0:  # Checking  balance
            self.balance = balance  # storing balance
        else:  # Fallback for condition
            self.balance = 0  # Automatically declared balance to 0
            print("Invalid amount!")

    def about_user(self):  # printing info about user
        print(
            f"Dear user your account name is {self.acc_name} and account number is : {self.acc_num} and balance is {self.balance}"
        )

    def depos(self, dep=0):  # deposit
        self.dep = dep

        if dep >= 2000:
            print("Deposit successful")
            self.balance += dep
            print(f"Amount after deposit is {self.balance}")
            self.history_list.append(f"Deposit:{dep}")
        else:
            dep = 0
            print("Deposit canceled")
            self.history_list.append(f"Deposit:{dep}")

    def with_draw(self, mon):
        self.mon = mon
        if mon < 1500:
            mon = 0
        if mon <= self.balance and mon > 1500:
            self.balance -= mon
            print(f"Money withdraw successfully, your balance now is {self.balance}")
        else:
            print("Invalid amount ")
        self.history_list.append(f"Withdrawal: {mon}")

    def transfer(self, other, sender=0):
        self.sender = sender
        self.history_list.append(f"Amount transfered:{sender} to {other.acc_name}")
        if sender >= 0:
            if self.balance >= sender:
                self.balance -= sender
                other.balance += sender
            print(
                f"Amount trransfered to : {other.acc_name}\n Money sended:{sender}\nCurrent balance of {self.acc_name} is: {self.balance},\n User {other.acc_name} updated balance is : {other.balance}"
            )
            if self.balance and self.acc_name == other.acc_name and other.balance:
                print("Self transfer not allowed")
        else:
            sender = 0
            print("Error 404!")

    def history(self, user_data):
        with open("Try.txt", "a") as f:
            f.write(f"{user_data.history_list}")


holder_1 = Bank_Account("A", 1234, 5000)
holder_1.about_user()
holder_1.depos(10000)
holder_1.with_draw(5000)
holder_1.history(holder_1)


holder_2 = Bank_Account("B", 1233, 10000)
holder_2.about_user()
holder_2.depos(0)
holder_2.with_draw(0)

holder_2.transfer(holder_1, 2200)
holder_1.transfer(holder_2, 25000)
holder_2.history(holder_2)
for x in range (1,21):#Testing changes in GitHub 
      print(x)
