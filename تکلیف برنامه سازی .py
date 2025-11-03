print("Hello, World!")  # چاپ عبارت Hello, World
# اولین برنامه در پایتون

if 5 > 2:
    print("Five is greater than two!")  # تورفتگی الزامی است
     # اگر شرط درست باشد، متن چاپ می‌شود
     
if 5 > 2:
print("Five is greater than two!")  # ❌ این خط خطای نحوی می‌دهد
 # اگر تورفتگی رعایت نشود، خطا می‌دهد
 
x = 5          # عدد صحیح
y = "Hello, World!"  
print(x)
print(y)
 # تعریف متغیرها
 
 # این یک کامنت است
print("Hello, World!")  # این هم یک کامنت در انتهای خط است

# This is a comment
# written in
# more than just one line
print("Hello, World!")
#چندخطی

"""
این هم یک توضیح چند خطی است
که با سه علامت نقل قول نوشته می‌شود
"""
print("Hello, World!")
#چند خطی با " " " سه تایی

x = 5
y = "John"
print(type(x))  # نوع x را نمایش می‌دهد
print(type(y))  # نوع y را نمایش می‌دهد
#نوع متغیر پایتون که ظروفی برای ذخیره داده هستند.

x = str(3)   
y = int(3)   
z = float(3) 

print(x)
print(y)
print(z)
#برای مشخص کردن نوع یک متغیر از Casting استفاده میکنیم.

x = "John"
y = 'John'
print(x, y)  # هر دو یکی هستند
#متغیرهای رشته ایی را می‌توان از نقل قول استفاده کرد.

a = 4
A = "Sally"
print(a)  
print(A)
#متغیرها به حروف بزرگ و کوچک حساس هستند.

x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)
#در پایتون امکان چند مقدار برای چند متغیر وجود دارد و باید باهم برابر باشند در غیراینصورت خطا میزند.

x = y = z = "Orange"
print(x)
print(y)
print(z)
#در پایتون امکام یک مقدار برای چند متغیر وجود دارد.

fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)
#مجموعه‌ایی از مقادیر را در یک لیست تاپل میکنیم ، که میتوانیم در متغیرها استخراج کنیم که به این کار unpacking گفته میشود.

x = "Python"
y = "is"
z = "awesome"
print(x, y, z)  # جدا با فاصله

print(x + " " + y + " " + z)  # جدا با +
#متغیرهای خروجی پایتون با print

x = 5
y = 10
print(x + y)  # جمع عددی
#متغیرهای خروجی اعداد

x = "awesome"

def myfunc():
    print("Python is " + x)  # استفاده از متغیر سراسری

myfunc()
#متغیرهای سراسری می توانند توسط همه، چه در داخل توابع و چ در خارج از آنها ، مورد استفاده قرار گیرند.

x = "awesome"

def myfunc():
    x = "fantastic"
    print("Python is " + x)  # از متغیر محلی استفاده می‌کند

myfunc()
print("Python is " + x)  # از متغیر سراسری استفاده می‌کند
#متغیر سراسری و محلی که در یک تابع قرار گرفته‌اند.

x = "awesome"

def myfunc():
    global x
    x = "fantastic"  # تغییر متغیر سراسری

myfunc()
print("Python is " + x)
#برای تغییر مقدار یک متغیر سراسری درون یک تابع ، با استفاده از کلمه کلیدی global به متغیر اشاره کنید.

x = "Hello World"
print(x)
print(type(x))  # رشته

x = 20
print(x)
print(type(x))  # عدد صحیح

x = ["apple", "banana", "cherry"]
print(x)
print(type(x))  # لیست

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))  # نوع frozenset
#اینا مثال های تنظیم نوع داده هستند که هنگام اختصاص دادن یک مقدار به یک متغیر تعیین میشود.

x = str("Hello World")
print(x, type(x))

x = int(20)
print(x, type(x))

x = list(("apple", "banana", "cherry"))
print(x, type(x))

x = bool(5)
print(x, type(x))
# مشخص کردن نوع داده با تابع سازنده

x = 1
y = 2.8
z = 1j
print(type(x))
print(type(y))
print(type(z))
#اعداد در پایتون
# انواع عددی: int, float, complex

x = float(1)    # از int به float
y = int(2.8)    # از float به int
z = complex(1)  # از int به complex
print(x, y, z)
print(type(x), type(y), type(z))
# تبدیل نوع عددی

print("Hello")
print('Hello')

print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')
#رشته‌های پایتون
# رشته‌ها با کوتیشن تکی یا دوتایی

a = """سلام
این یک رشته چندخطی است
در پایتون"""
print(a)
#رشته‌های چند خطی

a = "Hello, World!"
print(a[1])  
#رشته‌ها مثل آرایه هستند

for x in "banana":
    print(x)  # هر حرف جدا چاپ می‌شود
    #پیمایش رشته با حلقه
    
    a = "Hello, World!"
print(len(a)) 
#طول رشته

txt = "The best things in life are free!"
print("free" in txt)  
#چک کردن وجود رشته

b = "Hello, World!"
print(b[2:5])   # کاراکترهای 2 تا 4
print(b[:5])    # از ابتدا تا 4
print(b[2:])    # از 2 تا انتها
print(b[-5:-2]) # از انتها برش می‌زند
#برش رشته پایتون

a = " Hello, World! "
print(a.upper())     # حروف بزرگ
print(a.lower())     # حروف کوچک
print(a.strip())     # حذف فاصله اضافی
print(a.replace("H", "J"))  # جایگزینی
print(a.split(","))  # جدا کردن بر اساس کاما
#متدهای رشته پایتون

a = "Hello"
b = "World"
c = a + " " + b
print(c)
#الحاق متد رشته‌ها

age = 36
txt = f"My name is John, I am {age}"
print(txt)

price = 59
print(f"The price is {price:.2f} dollars")  # دو رقم اعشار
print(f"The price is {20 * 59} dollars")    # محاسبه داخل {}
#قالب‌بندی بصورت F-String

x = 10
y = 20
result = f"The sum of {x} and {y} is {x + y}."
print(result)

name = "Alice"
age = 30
greeting = f"Hello, I'm {name} and I'm {age} years old."
print(greeting)
#مثال ترکیبی از F-String

txt = 'It\'s alright.'
print(txt)

txt = "This will insert one \\ (backslash)."
print(txt)

txt = "Hello\nWorld!"   # خط جدید
print(txt)

txt = "Hello\tWorld!"   # تب
print(txt)

txt = "Hello \bWorld!"  # بک‌اسپیس
print(txt)
#کاراکتر گریز که یک بک اسلش است

print(10 > 9)
print(10 == 9)
print(10 < 9)

a = 200
b = 33
if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")

x = 200
print(isinstance(x, int)) 
#مقادیر بولی که به ما دو چیز را نشان میدهد : False - True 

x = 5
y = 3
print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x // y)
print(x ** y)
#عملگرهای ریاضی در پایتون

x = 5
x += 3
print(x)
#عملگرهای انتساب پایتون

x = 5
y = 3
print(x == y)
print(x != y)
print(x >= y)
#عملگرهای مقایسه‌ایی پایتون

x = 5
print(x > 3 and x < 10)
print(x > 3 or x < 4)
print(not (x > 3 and x < 10))
#عملگرهای منطقی پایتون

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)   # True چون هر دو یک شیء هستند
print(x is y)   # False چون دو شیء متفاوت‌اند
print(x == y)   # True چون مقدارشان یکی است
#عملگرهای هویت پایتون

x = ["apple", "banana"]
print("banana" in x)
print("pineapple" not in x)
#عملگرهای عضویت

print(6 & 3)  # AND بیتی
print(6 | 3)  # OR بیتی
#عملگرهای بیتی

print((6 + 3) - (6 + 3))  # پرانتز اولویت دارد
# خروجی: 0
#اولویت عملگرها