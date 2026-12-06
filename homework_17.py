#H-1
login = "admin"
if login == "admin":
    print("Xosh keldińiz!")
else:
    print("Login qáte!")

#H-2
num = -15
if num > 0:
    print("Úlken")
elif num < 0:
    print("Kishi")
else:
    print("Nol")

#H-3
num = 24
if num % 2 == 0:
    print("Jup san")
else:
    print("Taq san")

#H-4
age = 16
if 0 <= age <= 12:
    print("Bala.")
elif 13 <= age <= 17:
    print("Jas óspirim.")
elif 18 <= age <= 59:
    print("Úlken")
elif age >= 60:
    print("Kekse")

#H-5
txt = "Programming"
if len(txt) > 10:
    print("Uzın tekst")
elif len(txt) > 5:
    print("Ortacha tekst")
else:
    print("Qısqa tekst")

#H-6
temp = 28
if temp < 0:
    print("Suwıq")
elif 0 <= temp <= 20:
    print("Salqın")
elif 21 <= temp <= 35:
    print("Jıllı")
else:
    print("Issı")

#H-7
fruits = ["Alma", "Anar", "jzim", "Banan"]
if len(fruits) >= 5:
    print("Kóp element")
elif 3 <= len(fruits) <= 5:
    print("Ortasha")
else:
    print("Kem element")

#H-8
parol = "python12345"
if len(parol) >= 12:
    print("Kúshli parol")
elif len(parol) >= 8:
    print("Ortasha parol")
else:
    print("Kushsiz parol")

#H-9
numbers = [10, 20, 30, 15]
total = sum(numbers)
if total > 100:
    print("Úlken")
elif total > 50:
    print("Ortasha")
else:
    print("Kishi qosındı")

#H-10
login = "admin"
parol = "12345"
if login == "admin":
    if parol == "12345":
        print("Xosh keldińiz!")
    else:
        print("Parol naduris!")
else:
    print("Login qate!")

#H-11
product = True
price = 150000
if product:
    if price > 100_000:
        print("Qimbat tovar")
    else:
        print("Arzan tovar")
else:
    print("Tovar tawilmadi")

#H-12
username = "python"
password = "123456"
role = "admin"
if username == "python":
    if password == "123456":
        if role == "admin":
            print("Admin panel")
        else:
            print("Ápiwayı paydalanıwshı")
    else:
        print("Parol naduris")
else:
    print("Paydalanıwshı tabılmadı")

#H-13
numbers = [2, 5, 8, 11, 14]
for n in numbers:
    if n % 2 == 0:
        print(f"{n} - Jup")
    else:
        print(f"{n} - Taq")

#H-14
numbers = [10, -5, 0, 25, -8]
for n in numbers:
    if n > 0:
        print(f"{n} - Musbat")
    elif n < 0:
        print(f"{n} - Manfiy")
    else:
        print(f"{n} - Nol")

#H-15
fruits = ["Alma", "Banan", "Juzim", "Alma"]
for f in fruits:
    if f == "Alma":
        print(f"{f} - Qizil miywe")
    elif f == "Banan":
        print(f"{f} - Sari miywe")
    else:
        print(f"{f} - Basqa miywe")

#H-16
names = ["Ali", "Muhammad", "Vali", "Abdulloh"]
for name in names:
    if len(name) > 7:
        print(f"{name} - Uzin at")
    elif len(name) > 4:
        print(f"{name} - Otasha at")
    else:
        print(f"{name} - Qisqa at")

#H-17
students = ["Vali", "Sardor", "Aziz"]
if "Ali" in students:
    print("Ali alleqashan bar")
else:
    students.append("Ali")
    print("Ali qosildi")
print(students)

#H-18
fruits = ["Alma", "Banan", "Juzim", "Anar"]
if "Banan" in fruits:
    fruits.remove("Banan")
    print("Banan oshirildi")
else:
    print("Banan tawilmadi")
print(fruits)

#H-19
names = ["Ali", "Muhammad", "Vali", "Abdulloh"]
for name in names[:]:
    if len(name) <= 3:
        names.remove(name)
print(names)

#H-20
logins = ["user", "admin", "test"]
passwords = ["111", "12345", "222"]

for login, password in zip(logins, passwords):
    if login == "admin":
        if password == "12345":
            print("Admin dizimge kirdi")
        else:
            print("Admin paroli qate")
    else:
        print("Paydalaniwshi")

#H-21
names = ["Ali", "Muhammad", "Sardor", "Abdulloh"]
result = []

for name in names:
    if len(name) > 8:
        print(f"{name} - Juda uzin at")
        result.append(name)
    elif len(name) > 5:
        print(f"{name} - Ortasha at")
    else:
        print(f"{name} - Qisqa at")

print(result)

#H-22
products = ["Alma", "Banan", "Alma", "Juzm"]
counts = [15, 5, 3, 20]

for item, count in zip(products, counts):
    if item == "Alma":
        if count > 10:
            print("Alma jeteri")
        else:
            print("Alma az")
    else:
        print("Basqa tovar")
