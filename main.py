class Foydalanuvchi:
    def __init__(self, username, password):
        self.username = username
        self.password = password

class LoginTizimi:
    def __init__(self):
        self.foydalanuvchilar = {}

    def royxatdan_otish(self, username, password):
        if username in self.foydalanuvchilar:
            print("Bunday foydalanuvchi allaqachon mavjud")
        else:
            self.foydalanuvchilar[username] = Foydalanuvchi(username, password)
            print("Siz muvaffaqiyatli ro'yxatdan o'tdingiz")

    def kirish(self, username, password):
        if username in self.foydalanuvchilar:
            if self.foydalanuvchilar[username].password == password:
                print("Siz muvaffaqiyatli kirdingiz")
            else:
                print("Parol xato")
        else:
            print("Bunday foydalanuvchi mavjud emas")

    def parolni_uncha(self, username, eski_parol, yangi_parol):
        if username in self.foydalanuvchilar:
            if self.foydalanuvchilar[username].password == eski_parol:
                self.foydalanuvchilar[username].password = yangi_parol
                print("Sizning parolingiz muvaffaqiyatli o'zgartirildi")
            else:
                print("Eski parol xato")
        else:
            print("Bunday foydalanuvchi mavjud emas")

    def foydalanuvchi_ma_lumot(self, username):
        if username in self.foydalanuvchilar:
            print(f"Foydalanuvchi: {self.foydalanuvchilar[username].username}")
            print(f"Parol: {self.foydalanuvchilar[username].password}")
        else:
            print("Bunday foydalanuvchi mavjud emas")

def asosiy():
    login_tizimi = LoginTizimi()
    while True:
        print("1. Ro'yxatdan o'tish")
        print("2. Kirish")
        print("3. Parolni o'zgartirish")
        print("4. Foydalanuvchi ma'lumot")
        print("5. Chiqish")
        tanlov = input("Tanlang: ")
        if tanlov == "1":
            username = input("Username: ")
            password = input("Password: ")
            login_tizimi.royxatdan_otish(username, password)
        elif tanlov == "2":
            username = input("Username: ")
            password = input("Password: ")
            login_tizimi.kirish(username, password)
        elif tanlov == "3":
            username = input("Username: ")
            eski_parol = input("Eski parol: ")
            yangi_parol = input("Yangi parol: ")
            login_tizimi.parolni_uncha(username, eski_parol, yangi_parol)
        elif tanlov == "4":
            username = input("Username: ")
            login_tizimi.foydalanuvchi_ma_lumot(username)
        elif tanlov == "5":
            break
        else:
            print("Noto'g'ri tanlov")

asosiy()