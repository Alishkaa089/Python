# 1) Ucbucaq ve Kvadrat meselesi:
"""
Hansi fiquru oyrenmek isteyirsiz: 3 ve ya 4

Daxil olan reqeme gore proqram bizden onun terefleri qeder olculerini daxil etmeyimizi isteyir:
Ex1:
Birinci terefi daxil et: 4
Ikinci terefi daxil et: 4
Ucuncu terefi daxil et: 4

Result: Bu fiqur beraberterefli ucbucaqdir

Ex1:
Birinci terefi daxil et: 4
Ikinci terefi daxil et: 4
Ucuncu terefi daxil et: 4
Dorduncu terefi daxil et: 4

Result: Bu fiqur kvadratdir.

Ucbucagin dogru olub olmadigi şərtinidə yoxlayın.
"""
# 2) Sadə bir xeberdarliq_et adlı dekorator yaradın.
"""
Bu dekorator hər hansı bir funksiyanı işə salmazdan dərhal əvvəl ekrana "Diqqət! Funksiya işə düşür..." yazısını çıxarsın.
Sonra çox sadə bir topla(a, b) funksiyası yazın və yaratdığınız dekoratoru @ işarəsi ilə bu funksiyanın üzərinə əlavə edin. Kodu işlədib nəticəni yoxlayın!
"""
# 3) Avtomatik Bilet Kassanı (Generator)
"""
Təsəvvür edin ki, bankda və ya kinoteatrda növbə aparatısınız. Sizə hər dəfə müraciət ediləndə ardıcıl bir bilet nömrəsi verməlisiniz, amma aparat heç vaxt sönməməlidir (Sonsuz Dövr).
Tələb: bilet_ver() adlı bir generator funksiyası yazın. Bu funksiyanın içində while True: (sonsuz dövr) olsun. O, hər dəfə çağırılanda "BİLET-1", "BİLET-2", "BİLET-3" şəklində məlumat qaytarsın.
Funksiyanı yazdıqdan sonra ondan yalnız ilk 5 bileti alıb ekrana çap edin (qalanları üçün generatoru dondurulmuş vəziyyətdə saxlayın).
"""




# task1
# def task1():
#     secim = input("Hansi fiquru oyrenmek isteyirsiz? (3 ve ya 4): ")

#     if secim == "3":
#         a = float(input("1-ci teref: "))
#         b = float(input("2-ci teref: "))
#         c = float(input("3-cü teref: "))

#         if a <= 0 or b <= 0 or c <= 0:
#             print("Terefler musbet olmalidir!")
#             return

#         if not (a + b > c and a + c > b and b + c > a):
#             print("Bele bir ucbucaq ola bilmez!")
#             return

#         if a == b == c:
#             print("Bu beraberterefli ucbucaqdir")
#         elif a == b or a == c or b == c:
#             print("Bu beraberyanli ucbucaqdir")
#         else:
#             print("Bu muxtelifterefli ucbucaqdir")

#     elif secim == "4":
#         a = float(input("1-ci teref: "))
#         b = float(input("2-ci teref: "))
#         c = float(input("3-cü teref: "))
#         d = float(input("4-cü teref: "))

#         if a <= 0 or b <= 0 or c <= 0 or d <= 0:
#             print("erefler musbet olmalidir!")
#             return

#         if a == b == c == d:
#             print("Bu kvadratdir")
        
#         elif a == c and b == d:
#             print("Bu duzbucaqli fiqur ola biler")
        
#         else:
#             print("Bu umumi dordbucaqdir")

#     else:
#         print("Yanlis secim! 3 ve ya 4 daxil edin.")

# task1()



# task2
"""
def xeberdarliq_et(func):
    def wrapper(a, b):
        print("Diqqet! Funksiya ise dusur...")
        return func(a, b)
    return wrapper  

@xeberdarliq_et
def topla(a, b):
    return a + b

print(topla(5, 10))
"""


# task3
def task3():
    def bilet_ver():
        say = 1
        while True:
            yield f"BILET-{say}"
            say += 1
    kassa = bilet_ver()
    for _ in range(10):
        print(next(kassa))

task3()