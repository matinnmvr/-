fruits = ['apple', 'banana', 'cherry']
print(fruits)  # چاپ لیست
#ساخت یک لیست ساده


# append: اضافه کردن یک عنصر به انتهای لیست
fruits = ['apple', 'banana', 'cherry']
fruits.append("orange")  # اضافه کردن پرتقال
print(fruits)

# اضافه کردن یک لیست به عنوان یک عنصر
a = ["apple", "banana", "cherry"]
b = ["Ford", "BMW", "Volvo"]
a.append(b)  # کل لیست b به عنوان یک عنصر اضافه می‌شود
print(a)


fruits = ['apple', 'banana', 'cherry', 'orange']
fruits.clear()
print(fruits)  # لیست خالی می‌شود
# clear: خالی کردن لیست


fruits = ['apple', 'banana', 'cherry', 'orange']
x = fruits.copy()
print(x)
# copy: ایجاد یک کپی از لیست


fruits = ['apple', 'banana', 'cherry']
x = fruits.count("cherry")  # چند بار cherry آمده؟
print(x)

# مثال دیگر
points = [1, 4, 2, 9, 7, 8, 9, 3, 1]
x = points.count(9)
print(x)
# متد count برای شمارش تعداد یک مقدار در لیست استفاده میشه


fruits = ['apple', 'banana', 'cherry']
cars = ['Ford', 'BMW', 'Volvo']
fruits.extend(cars)
print(fruits)
#متد extend اضافه کردم عنصر یه لیست به لیست دیگه‌س


fruits = ['apple', 'banana', 'cherry']
x = fruits.index("cherry")
print(x)

fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango', 'orange', 'cherry']
x = fruits.index("cherry", 4) 
print(x)
#متد index پیداکردن موقعیت یک مقدار در لیست هستش


fruits = ['apple', 'banana', 'cherry']
fruits.insert(1, "orange")  # درج orange در اندیس 1
print(fruits)
# متد insert برای درج مقدار در یک موقعیت مشخص است 


fruits = ['apple', 'banana', 'cherry']
fruits.pop(1)   
print(fruits)

my_list = [10, 20, 30]
x = my_list.pop()  
print(my_list)
print(x)

fruits = ['apple', 'banana', 'jerry']
fruits = fruits.pop(1)  
print(fruits)
#متد pop یعنی حذف عنصر با اندیس مشخص و برگرداندن مقدارش


fruits = ['apple', 'banana', 'cherry', 'banana']
fruits.remove("banana")  # فقط اولین banana حذف می‌شود
print(fruits)
# متد remove یعنی حذف اولین مقدار موردنظر


my_list = [1, 2, 3]
del my_list[1]  
print(my_list)

# متد del یعنی حذف یک عنصر یا حذف یک لیست
# del my_list  # کل لیست حذف می‌شود


fruits = ['apple', 'banana', 'cherry']
fruits.reverse()
print(fruits)
# متد reverse یعنی معکوس کردن


cars = ['Ford', 'BMW', 'Volvo']
cars.sort()
print(cars)
# متد sort یعنی مرتب بصورت صعودی


# ساخت یک تاپل ساده با پرانتز
thistuple = ("apple", "banana", "cherry")
print(thistuple)


# تاپل ها مرتب و غیرقابل تغییرند،
# یعنی نمی‌توان آیتم‌ها را تغییر، حذف یا اضافه کرد.
thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)


thistuple = tuple(("apple", "banana", "cherry"))  # نیاز به دو پرانتز دارد
print(thistuple)

my_list = [1, 2, 3]
my_tuple = tuple(my_list)
print(my_tuple)
# برای ساخت تاپل از tuple() استفاده میشه


thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])  
# اندیس منفی یعنی شروع از آخر 


thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")

print(thistuple[2:5])

print(thistuple[:4])
# محدود کردن اندیس ها


thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")

print(thistuple[-4:-1])
# محدوده با اندیس منفی


thistuple = ("apple", "banana", "cherry")

if "apple" in thistuple:
    print("Yes, 'apple' is in the fruits tuple")
    # بررسی وجود یک مقدار در تاپل 
    
    
    x = ("apple", "banana", "cherry")
y = list(x)       
y[1] = "kiwi"     
x = tuple(y)    
print(x)
#تغییر تاپل با تبدیل به لیست


thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
print(thistuple)
# اضافه کردن آیتم به تاپل با تبدیل به لیست 


thistuple = ("apple", "banana", "cherry")
del thistuple
# print(thistuple)  # خطا می‌دهد چون تاپل حذف شده
# حذف کامل یک تاپل 


fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)
#بازکردن همه متغیرها 


fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, yellow, *red) = fruits

print(green)
print(yellow)
print(red)  
# استفاده از * برای گرفتن مقادیر اضافی


thistuple = ("apple", "banana", "cherry")

for x in thistuple:
    print(x)
    # حلقه for
    
    
    thistuple = ("apple", "banana", "cherry")

i = 0
while i < len(thistuple):
    print(thistuple[i])
    i += 1
    # حلقه while روی تاپل
    
    
tuple1 = ("a", "b", "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)

fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple)
# اتصال دو تاپل 


thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.count(5)
print(x)
# count یکی از متدهای تاپل


thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.index(8)
print(x)
# index یکی از متدهای تاپل 


# ساخت یک مجموعه با براکت‌های {}
thisset = {"apple", "banana", "cherry"}
print(thisset)  


myset = {"apple", "banana", "cherry"}
print(type(myset))  
# نوع مجموعه ها از set هستند


thisset = set(("apple", "banana", "cherry"))  
print(thisset)
# ساخت مجموعه با تابع set()


thisset = {"apple", "banana", "cherry"}

for x in thisset:
    print(x)   
    #پیمایش با حلقه for
    
    
thisset = {"apple", "banana", "cherry"}
thisset.add("orange")  
print(thisset)
# اضافه کردن آیتم با add


thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

thisset.update(tropical)
print(thisset)
# اضافه کردن چند آیتم با update


thisset = {"apple", "banana", "cherry"}
thisset.remove("banana")  
print(thisset)
# حذف مقدار با remove


thisset = {"apple", "banana", "cherry"}
thisset.discard("banana")  
print(thisset)
# حذف مقدار با discard


thisset = {"apple", "banana", "cherry"}

x = thisset.pop()  
print(x)           
print(thisset)
# حذف تصادفی با pop


thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)  
# خالی کزدن مجموعه با clear


thisset = {"apple", "banana", "cherry"}
del thisset
# حذف کامل مجموعه با del


set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1.union(set2)
print(set3)
# ترکیب دو مجموعه 


x = {"a", "b", "c"}
y = (1, 2, 3)

z = x.union(y)
print(z)
# union با انواع داده دیگر 


set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set1.update(set2)  
print(set1)
# آپدیت مجموعه


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.intersection(set2)
print(set3)  
# اشتراک دو مجموعه


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "apple"}

set3 = set1.difference(set2)
print(set3)
# آیتم های موجود در مجموعه اول که در دومی نیست.


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "apple"}

set3 = set1.symmetric_difference(set2)
print(set3)
# همه آیتم ها بجز مقادیر مشترک


mylist = ['apple', 'banana', 'cherry']
x = frozenset(mylist)

print(x)  
# ساخت frozenset


mylist = ['apple', 'banana', 'cherry']
x = frozenset(mylist)
# خطا هنگام تغییر frozenset


# ساخت یک دیکشنری (کلید → مقدار)
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(thisdict)


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print(thisdict["brand"])  
# دسترسی به مقدار با کلید


thisdict = dict(name="John", age=36, country="Norway")
print(thisdict)
# ساخت دیکشنری با dict


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = thisdict.get("model")
print(x)
# دسترسی به مقدار با get


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = thisdict.keys()
print(x)
# لیست کلیدهای دیکشنری


car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = car.keys()
print(x)   

car["color"] = "white"   
print(x)  
# مشاهده تغییر کلیدها هنگام تغییر دیکشنری


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = thisdict.values()
print(x)
# values : لیست مقدارها 


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = thisdict.items()
print(x)
# جفت کلید و مقدار


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

if "model" in thisdict:
    print("Yes, 'model' is a key in the dictionary")
    # بررسی وجود یک کلید با in 
    
    
    thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict.update({"year": 2020})  
print(thisdict)
# آپدیت کردن کلید جدید


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict["color"] = "red"   
print(thisdict)
# اضافه کردن کلید جدید


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict.pop("model") 
print(thisdict)
# حذف یک کلید مشخص با pop


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict.popitem()
print(thisdict)
# حذف آخرین آیتم با popitem


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

del thisdict["model"]
print(thisdict)
# حذف یک آیتم خاص با del


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

del thisdict
# print(thisdict) # خطا: دیکشنری حذف شده است
# حذف کامل دیکشنری


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

for x in thisdict:
    print(thisdict[x])  
 # حلقه for و چاپ مقدارها
 
 
thisdict =  {
    "brand":"Ford",
    "model":"Mustang",
    "year":1964 
}

mydict = thisdict.copy()
print(mydict)
# کپی گرفتن از دیکشنری


thisdict = {
    "brand":"Ford",
    "model":"Mustang",
    "year":1964 
}

mydict = dict(thisdict)
print(mydict)
# روش dict


myfamily = {
    "child1": {
        "name": "Emil",
        "year": 2004
    },
    "child2": {
        "name": "Tobias",
        "year": 2007
    },
    "child3": {
        "name": "Linus",
        "year": 2011
    }
}

print(myfamily)
# ساخت دیکشنری چند سطحی


child1 = {
    "name": "Emil",
    "year": 2004
}
child2 = {
    "name": "Tobias",
    "year": 2007
}
child3 = {
    "name": "Linus",
    "year": 2011
}

myfamily = {
    "child1": child1,
    "child2": child2,
    "child3": child3
}

print(myfamily)
# ساخت مجزا و ترکیب دیکشنری


myfamily = {
    "child1": {"name": "Emil", "year": 2004},
    "child2": {"name": "Tobias", "year": 2007},
    "child3": {"name": "Linus", "year": 2011}
}

print(myfamily["child2"]["name"])
# دسترسی به مقدار در دیکشنری تو در تو


myfamily = {
    "child1": {"name": "Emil", "year": 2004},
    "child2": {"name": "Tobias", "year": 2007},
    "child3": {"name": "Linus", "year": 2011}
}

for key, obj in myfamily.items():  
    print(key)
    for key2 in obj:  
        print(key2 + ":", obj[key2])
        # حلقه روی دیکشنری های تو در تو
        
        
a = 33
b = 200

if b > a:
    print("b is greater than a")
    #شرط های ساده مثل if
    
    
    a = 33
b = 200

if b > a:
	print("b is greater than a")
# اهمیت تورفتگی در پایتون


a = 33
b = 33

if b > a:
    print("b is greater than a")

elif a == b:
    print("a and b are equal")
    # شرط elif 
    
    
    a = 200
b = 33

if b > a:
    print("b is greater than a")

elif a == b:
    print("a and b are equal")

else:
    print("a is greater than b")
    # شرط else
    
    
    x = 41

if x > 10:
    print("Above ten,")
    
    if x > 20:
        print("and also above 20!")
    else:
        print("but not above 20.")
        # if تو در تو 
        
        
        score = 85

if score >= 90:
	print("Grade: A")

elif score >= 80 and score < 90:
    print("Grade: B")

elif score >= 70:
    print("Grade: C")

else:
    print("Grade: F")
    # مثال شرط های ترکیبی
    
    
    day = 4

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
        # دستور match ، مشابه switch
        
        day = 4

match day:
    case 6:
        print("Today is Saturday")
    case 7:
        print("Today is Sunday")
    case _:  
        print("Looking forward to the Weekend")
        # مقدار پیش فرض در match
        
        
        month = 5
day = 4

match day:
    case 1 | 2 | 3 | 4 | 5 if month == 4:
        print("A weekday in April")

    case 1 | 2 | 3 | 4 | 5 if month == 5:
        print("A weekday in May")

    case _:
        print("No match")
        # شرط نگهبان در match
        
        
        i = 1

while i < 6:   
    print(i)
    i += 1     
    # حلقه while
    
    
    i = 1

while i < 6:
    print(i)

    if i == 3:
        break   # توقف حلقه

    i += 1
    # break در while 
    
    
    i = 0

while i < 6:
    i += 1

    if i == 3:
        continue   

    print(i)
    # continue در while
    
    
    i = 1

while i < 6:
    print(i)
    i += 1

else:
    print("i is no longer less than 6")
    # else در while 
    
    
    fruits = ["apple", "banana", "cherry"]

for x in fruits:
    print(x)
    if x == "banana":
        break
        # for : در حلقه break
        
        
        