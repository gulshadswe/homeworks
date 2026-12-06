#H-1
try:
    jas = int(input("jasinizdi kieitin: "))
    print(f"sizdin jasiniz: {jas}")
except ValueError:
    print("qatelik: iltimas jasti san menen kiritin!")

#H-2
try:
    san1 = float(input("1-sandi kiritin: "))
    san2 = float(input("2-sandi kiritin: "))
    natiyje = san1 / san2
    print(f"natiyje: {natiyje}")
except ZeroDivisionError:
    print("qatrlik: sandi nolde boliw mumkin emes!")
except ValueError:
    print("qatelik: tek san kiritin!")

#H-3
miyweler = ["alma", "banan", "anar", "juzim", "shabdali"]

try:
    index = int(input("Index kiritin: "))
    print(f"Siz tanlagan miywe: {miyweler[index]}")
except IndexError:
    print("qatelik:bundau index joq! 0den 4gr shekem san kiritin.")
except ValueError:
    print("qatelik: putin san kiritin!")

#H-4
try:
    tuwilgan_jil = int(input("Tuwilgan jiliniz: "))
    hazirgi_jil = 2026
    if tuwilgan_jil > hazirgi_jil:
        print("tuwilgan jil naduris!")
    else:
        jas = hazirgi_jil - tuwilgan_jil
        print(f"sizdin jasiniz: {jas}")
except ValueError:
    print("qatelik: jildi san menen kiritin!")

#H-5
qiymatlar = ['a', '3', '4', '0', 'a']

for el in qiymatlar:
    try:
        san = int(el)
        natiyje = 100 // san
        print(f"100 // {san} = {natiyje}")
    except ValueError:
        print(f"'{el}' - INT ga otkerip bolmaydi!")
    except ZeroDivisionError:
        print("0 - ge boliw mukin emes!")
