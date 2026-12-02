class Intro:
    def __init__(self):
        self.name = ""
        self.number = ""

    def ask_info(self):
        # 1. Ismni so'rash va tekshirish
        while True:
            name = input("Ismingizni kiriting: ").strip()
            if name.isalpha() and len(name) >= 2:
                self.name = name.capitalize()
                break
            print("⚠️ Ism faqat harflardan iborat bo'lishi va kamida 2 ta harfdan tashkil topishi kerak!")

        # 2. Telefon raqamni so'rash va tekshirish
        while True:
            number = input("Telefon raqamingizni kiriting (masalan: 901234567): ").strip()
            if number.isdigit() and len(number) == 9:
                self.number = "+998" + number
                break
            print("⚠️ Xato! Raqam faqat sonlardan iborat bo'lishi va aynan 9 ta raqam bo'lishi kerak.")

    def show_welcome(self):
        print(f"\n✅ Xush kelibsiz, {self.name}! Sizning raqamingiz: {self.number}")


class WindowCalculator:
    def __init__(self):
        self.product_type = ""
        self.width = 0.0
        self.height = 0.0
        self.color = ""
        self.opening = ""
        self.price_per_sqm = 0
        self.extra_cost = 0

    def choose_product(self):
        while True:
            print("\n--- Buyurtma turini tanlang ---")
            print("1. Deraza")
            print("2. Eshik")
            print("3. Vitraj / Rom")
            
            choice = input("Tanlovingizni kiriting (1/2/3): ").strip().lower()
            if choice in ["1", "deraza"]:
                self.product_type = "Deraza"
                self.price_per_sqm = 850_000
                break
            elif choice in ["2", "eshik"]:
                self.product_type = "Eshik"
                self.price_per_sqm = 1_000_000
                break
            elif choice in ["3", "vitraj", "rom"]:
                self.product_type = "Vitraj / Rom"
                self.price_per_sqm = 950_000
                break
            print("⚠️ Noto'g'ri tanlov! 1, 2 yoki 3 ni kiriting.")

    def ask_dimensions(self):
        # 1. Eni va bo'yi
        while True:
            try:
                print(f"\n--- {self.product_type} o'lchamlarini kiriting ---")
                self.width = float(input(f"{self.product_type} enini kiriting (metrda, masalan 1.5): "))
                self.height = float(input(f"{self.product_type} bo'yini kiriting (metrda, masalan 2.0): "))
                if 0.3 <= self.width <= 10.0 and 0.3 <= self.height <= 10.0:
                    break
                print("⚠️ O'lcham 0.3 metrdan 10 metrgacha bo'lishi kerak!")
            except ValueError:
                print("⚠️ Faqat son kiriting!")

        # 2. 4 xil rang tanlash
        while True:
            print("\n--- Rangni tanlang ---")
            print("1. Oq")
            print("2. Qora (Mokriy asfalt)")
            print("3. Jigarrang (Yodviy)")
            print("4. Oltin dub (Yog'och rang)")
            
            color = input("Tanlovingiz (1-4 yoki nomini yozing): ").strip().lower()
            if color in ["1", "oq"]:
                self.color = "Oq"
                break
            elif color in ["2", "qora", "mokriy", "mokriy asfalt"]:
                self.color = "Qora (Mokriy asfalt)"
                self.price_per_sqm += 200_000
                break
            elif color in ["3", "jigarrang", "yodviy"]:
                self.color = "Jigarrang (Yodviy)"
                self.price_per_sqm += 250_000
                break
            elif color in ["4", "oltin dub", "yog'och", "laminatsiya"]:
                self.color = "Oltin dub (Yog'och rang)"
                self.price_per_sqm += 300_000
                break
            print("⚠️ 1 dan 4 gacha raqam yoki rang nomini kiriting!")

        # 3. Ochilish yo'nalishi va mexanizmi
        while True:
            print("\n--- Ochilish yo'nalishini tanlang ---")
            print("1. O'ngga (tashqariga)")
            print("2. Chapga (tashqariga)")
            print("3. O'ngga ichkariga")
            print("4. Chapga ichkariga")
            print("5. Slojniy (murakkab ochilish)")
            
            mech = input("Tanlovingiz (1-5 yoki yo'nalishni yozing): ").strip().lower()
            if mech in ["1", "o'ngga", "ongga"]:
                self.opening = "O'ngga (tashqariga)"
                break
            elif mech in ["2", "chapga"]:
                self.opening = "Chapga (tashqariga)"
                break
            elif mech in ["3", "o'ngga ichkariga", "ongga ichkariga"]:
                self.opening = "O'ngga ichkariga"
                break
            elif mech in ["4", "chapga ichkariga"]:
                self.opening = "Chapga ichkariga"
                break
            elif mech in ["5", "slojniy", "murakkab"]:
                self.opening = "Slojniy (Murakkab mexanizm)"
                self.extra_cost = 150_000
                break
            print("⚠️ 1 dan 5 gacha raqam yoki ochilish yo'nalishini yozing!")

    def show_summary(self, customer_name, customer_number):
        area = round(self.width * self.height, 2)
        total_price = (area * self.price_per_sqm) + self.extra_cost
        
        print("\n" + "=" * 45)
        print(f"🧾 AKFA PRO — YAKUNIY HISOB-KITOB")
        print(f"👤 Mijoz: {customer_name} ({customer_number})")
        print(f"📦 Mahsulot: {self.product_type}")
        print(f"📐 O'lcham: {self.width}m x {self.height}m ({area} kv.m)")
        print(f"🎨 Rang: {self.color}")
        print(f"🚪 Ochilishi: {self.opening}")
        print(f"💰 Jami taxminiy narx: {total_price:,.0f} so'm")
        print("=" * 45)


# Dasturni ishga tushirish qismi
user_intro = Intro()
user_intro.ask_info()
user_intro.show_welcome()

calculator = WindowCalculator()
calculator.choose_product()
calculator.ask_dimensions()
calculator.show_summary(user_intro.name, user_intro.number)