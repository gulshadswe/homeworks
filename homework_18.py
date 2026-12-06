#H-1 
san = 1
while san <= 10:
    print(san)
    san += 1

#H-2
san = 1
while san <= 20:
    if san % 2 == 0:
        print(san)
    san += 1

#H-3
for i in range(1, 6):
    print(f"{i} nin kvadrati: {i ** 2}")

#H-4
for i in range(10, 0, -1):
    print(i)

#H-5
while True:
    san = int(input("San kiritin: "))
    if san == 0:
        print("Dastur tamam!")
        break
    elif son > 0:
        print("Musbat son")
    else:
        print("Manfiy son")

#h-6
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]
for name in names:
    if name == "Sardor":
        break
    print(name)

#H-7
numbers = [5, -3, 8, -1, 10, 4]
for n in numbers:
    if n < 0:
        continue
    print(n)

#H-8
numbers = [10, 20, 30, 50, 40, 15]
jiynaq = 0
for n in numbers:
    jiynaq += n
    print(jiynaq)
    if jiynaq > 100:
        print("Jiynaq 100den asti!")
        break

#H-9
while True:
    print("1. Salem")
    print("2. Shigiw")
    
    tanlov = input("Tanlan: ")
    
    if Tanlaw == "1":
        print("Salem!")
    elif Tanlaw == "2":
        print("Dastur tamamlandi!")
        break

#H-10
sanlar = [10, -5, 20, 0, 30, -2, 40]
for s in sanlar:
    if s < 0:
        continue
    if s == 0:
        break
    print(s)
