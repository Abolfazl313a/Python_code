
from datetime import datetime
import random

# ---------- متغیرهای سراسری برنامه ----------
users_list = {}   # اطلاعات همه‌ی کاربران ثبت‌شده (key = نام کاربری)
item_dic = {}     # اطلاعات همه‌ی کالاهای فروشگاه (key = نام کالا)
item_list = []    # فقط اسم کالاها، برای چک سریع "آیا این کالا وجود دارد؟"
order_list = {}   # همه‌ی سفارش‌های ثبت‌شده (key = کد ۱۰ رقمی سفارش)

this_user = None  # اکانتِ کاربری که الان لاگین کرده؛ تا وقتی لاگین نکرده None می‌ماند
check = True       # وقتی False باشد یعنی «باید حلقه‌ی ورود/ثبت‌نام اجرا شود»
buy_check = False  # وقتی True باشد یعنی «کاربر گزینه‌ی خرید را زده، برو تو حلقه‌ی خرید»
py = True          # کنترل‌کننده‌ی حلقه‌ی داخلیِ منو (نه کل برنامه)
exit_app = False   # فقط وقتی True شود که کاربر گزینه‌ی «خروج کامل» را بزند

#بخش ۱:اطلاعات حساب کاربری

class Delivery:
    """اطلاعات آدرس و نحوه‌ی ارسال سفارش."""
    def __init__(self, city, postal_code, type):
        self.city = city
        self.postal_code = postal_code
        self.type = type

    def __str__(self):
        return ("شهر: " + self.city +
                " | کد پستی: " + self.postal_code +
                " | نحوه ارسال: " + self.type)


class Account:
    """حساب کاربری هر مشتری؛ همچنین خودش را داخل users_list هم ثبت می‌کند."""
    def __init__(self, username, name, password, balance, postal, city):
        self.username = username
        self.name = name
        self.password = password
        self.balance = balance
        self.city = city
        self.postal = postal
        self.create_time = datetime.now()
        self.delivery = Delivery(self.city, self.postal, "post")

        users_list[self.username] = {
            "name": self.name,
            "password": self.password,
            "balance": self.balance,
            "city": self.city,
            "postal": self.postal,
            "create_time": self.create_time,
            "account": self,
            "delivery": self.delivery
        }


# ---------- ساخت چند حساب نمونه برای تست (فقط یک‌بار، بیرون حلقه‌ها) ----------
acc1 = Account("ali", "Ali Ahmadi", "123456", 50000, "556778", "Karaj")
acc2 = Account("sara", "Sara Mohammadi", "654321", 82000, "333456", "Tehran")
acc3 = Account("amir", "Amir Hosseini", "111111", 30000, "788908", "Isfahan")
acc4 = Account("reza", "Reza Karimi", "987654", 120000, "168932", "Mashhad")
acc5 = Account("nima", "Nima Shakiba", "246810", 65000, "178934", "Yazd")


#  بخش ۲: توابع و کلاس‌های مربوط به کالا، سفارش و فاکتور

def create_code():
    """یک کد ۱۰ رقمی تصادفی برای شماره‌ی سفارش می‌سازد (به‌صورت رشته)."""
    cha = "0123456789"
    c = 10
    i = 0
    codec = ""
    while not i >= c:
        codec += random.choice(cha)
        i += 1
    return codec


class Item:
    """یک کالای موجود در فروشگاه."""
    def __init__(self, name, quan, price):
        self.name = name
        self.quan = quan
        self.price = price
        item_list.append(self.name)
        item_dic[self.name] = {
            "quan": self.quan,
            "price": self.price,
            "item": self
        }

    def show_info(self):
        """نمایش خلاصه‌ی اطلاعات کالا قبل از خرید."""
        print("نام کالا:", self.name)
        print("موجودی کالا:", self.quan)
        print("قیمت کالا:", self.price)


class Order:
    """ثبت یک سفارش برای یک کالای مشخص، به نام یک مشتری."""
    def __init__(self, custumer, item):
        self.custumer = custumer
        self.item = item
        self.oredertime = datetime.now()   # زمان دقیق ثبت سفارش
        self.code = create_code()          # کد یکتای سفارش (رشته‌ی ۱۰ رقمی)

        if item.quan > 0:
            self.f = "سفارش شما ثبت شد"
            self.p = True
            order_list[self.code] = {
                "custumer": self.custumer,
                "item": self.item.name,
                "time": str(self.oredertime),
                "code": self.code
            }
        else:
            self.f = "موجودی کالا کافی نیست."
            self.p = False


class Bill:
    """فاکتور نهایی خرید؛ شامل کالا، قیمت، آدرس تحویل و تاریخ ثبت سفارش."""
    def __init__(self, order, delivery):
        self.order = order
        self.delivery = delivery
        self.total_price = order.item.price

    def __str__(self):
        order_date = self.order.oredertime.strftime("%Y-%m-%d %H:%M")
        return ("فاکتور خرید | کد سفارش: " + self.order.code +
                " | تاریخ ثبت سفارش: " + order_date +
                " | قیمت کل: " + str(self.total_price) +
                " | آدرس تحویل: " + str(self.delivery) +
                " | از انتخاب شما سپاس گذاریم.")


item1 = Item("Laptop", 10, 40000)
item2 = Item("Mouse", 18, 2000)
item3 = Item("Keyboard", 15, 5000)
item4 = Item("Monitor", 8, 10000)

#بخش سوم: حلقه همیشگی برنامه

while not exit_app:

    # ----- ۳.۱ منوی اصلی -----
    py = True
    while py:
        u = int(input(""" Welcome to Shop.

1-Sign in - sign up

2-Sign out

3-Buy

4-Order tracking

5-About us

6-Exit """))

        if u == 1:
            # ثبت نام یا ورود:
            check = False
            py = False

        elif u == 2:
            # خروج از حساب فعلی
            if this_user is not None:
                print("شما از حساب خود خارج شدید.")
                this_user = None
            else:
                print("شما از قبل هم حسابی نداشتید.")

        elif u == 3:
            # خرید کاربر
            if this_user is None:
                print("اول باید وارد حساب خود شوید.")
            else:
                buy_check = True
                py = False

        elif u == 4:
            cod_u = input("کد سفارش را وارد کنید: ").strip()
            if cod_u in order_list:
                print(order_list[cod_u])
                print(order_list[cod_u]["custumer"])
                print(str(order_list[cod_u]["item"]))
                print(str(order_list[cod_u]["time"]))
                print("اگر سفارش به دست شما نرسیده با پشتیبانی تماس بگیرید.")
            else:
                print("سفارشی با این کد پیدا نشد.")

        elif u == 5:
            print(""" Shop 313

Creator : Abolfazl313

Language : python

Time create : 2026/07/31

Contact us : @Abolfazl_i313 (Telegram)""")

        elif u == 6:
            print("خدانگهدار.")
            exit_app = True
            py = False

        else:
            print("گزینه نامعتبر است، دوباره تلاش کنید.")

    # بسته شدن کامل برنامه:
    if exit_app:
        break

    # ----- ۳.۲ حلقه‌ی ورود / ثبت‌نام -----
    
    while check == False:
        user_input = input("ورود | ثبت نام | خروج: ")

        if user_input == "ورود":
            username1 = input("نام کاربری حساب خود را وارد کنید: ")
            if username1 in users_list:
                password1 = input("رمزعبور خود را وارد کنید: ")
                if password1 == users_list[username1]["password"]:
                    check = True
                    print("ورود شما موفقیت آمیز بود.")
                    this_user = users_list[username1]["account"]
                else:
                    print("رمز عبور اشتباه است!")
            else:
                print("نام کاربری اشتباه است.")

        elif user_input == "ثبت نام":
            username1 = input("نام کاربری موردنظر خود را وارد کنید: ")
            if username1 not in users_list:
                password1 = input("رمزعبور خود را وارد کنید: ")
                balance1 = int(input("مشخص کنید که میخواهید کیف پول خود را چقدر شارژ کنید: "))
                name1 = input("نام خود را وارد کنید: ")
                city1 = input("نام شهر خود را بنویسید: ")
                postal1 = input("کد پستی خود را وارد کنید: ")
                this_user = Account(username1, name1, password1, balance1, postal1, city1)
                print("ثبت نام شما موفقیت آمیز بود، میتوانید از بین محصولات ما خرید کنید.")
                check = True
            else:
                print("این نام کاربری قبلا ثبت شده است.")

        elif user_input == "خروج":
            print("به منوی اصلی برگشتید.")
            check = True  
            break

        else:
            print("گزینه نامعتبر است، دوباره تلاش کنید.")

    # ----- ۳.۳ حلقه‌ی خرید -----

    while this_user is not None and buy_check == True:
        print("کالا ها:", item_list)
        cmd = input("اسم کالایی که قصد خریدش را دارید وارد کنید (یا 'خروج' برای پایان): ")

        if cmd == "خروج":
            print("به منوی اصلی برگشتید.")
            buy_check = False
            break

        if cmd in item_list and item_dic[cmd]["quan"] > 0:
            item_dic[cmd]["item"].show_info()
            cd = input("(ادامه...)")
            if cd == "ادامه":
                pass
            else:
                continue

            if this_user.balance >= item_dic[cmd]["price"]:
                item_obj = item_dic[cmd]["item"]
                new_order = Order(this_user.name, item_obj)

                if new_order.p:
                    item_obj.quan -= 1
                    item_dic[cmd]["quan"] -= 1
                    this_user.balance -= item_dic[cmd]["price"]

                    new_delivery = this_user.delivery
                    new_bill = Bill(new_order, new_delivery)

                    print(new_order.f)
                    print(new_bill)
                else:
                    print(new_order.f)
            else:
                print("موجودی حساب شما کم است.")
        else:
            print("متاسفانه این کالا موجود نیست.")
           

#این کد یک پروژه شبیه سازیه که هدف از ساختنش تمرین مفاهیم پیشرفته پایتون بوده.
#این کد برای ذخیره و ثبت شدن در گیت هاب سازنده اپلود میشه
#در بخش هایی از کد برای دیباگ و تنظیم تو رفتگی ها و کامنت گذاری از Ai استفاده شده، اما منطق برنامه تماما دست نویسه


#پایان کد