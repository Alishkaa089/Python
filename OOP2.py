"""
Tapşırıq 1: "Heyvanlar Aləmi və Duck Typing"
- "Qartal" və "Teyyare" adlı iki fərqli sinif yaradın.
 Bu siniflərin bir-biri ilə heç bir qohumluğu (inheritance) olmasın.
- Hər iki sinfə "uc()" metodu əlavə edin. 
Qartal üçün "Qartal qanad çalaraq uçur", Təyyarə üçün "Təyyarə mühərriklə uçur" çap edilsin.
- Çöldə "goy_uzune_ bax(obyekt)" adlı funksiya yazın.
 Bu funksiya daxilinə gələn obyektin kimliyini yoxlamadan sadəcə "uc()" metodunu çağırsın. 
 (Duck Typing sınağı).

Tapşırıq 2: "Hero vs Monster" (Inheritance & Overriding)
- "Personaj" adlı ana sinif yaradın: ad, can atributları olsun.
- "Doyuscu" sinfi yaradın (Personajdan miras alsın). "hucum_et()" metodu "Qılıncla zərbə endirdi!" desin.
- "Sehrbaz" sinfi yaradın (Personajdan miras alsın). 
Eyni adlı "hucum_et()" metodunu əzin (override) və "Alov topu atdı!" yazdırın.
- Bu personajları bir listə yığın və dövr (loop) vasitəsilə hamısını eyni anda hücuma keçirdin (Polymorphism).

Tapşırıq 3: "Kitabxana Sistemi" (Class Methods & Properties)
- "Kitab" sinfi yaradın: __ad, __muellif (gizli atributlar).
- "@property" istifadə edərək bu atributlar üçün getter və setter yazın 
(Məsələn, kitab adı boş qoyula bilməz).
- "@classmethod" yaradın: "str_ile_yarat(melumat)".
 Bu metod "Səfillər-Viktor Hüqo" kimi bir mətni qəbul edib onu parçalasın və yeni bir Kitab obyekti qaytarsın.
"""

#Task1
# class Qartal:
#     def uc(self):
#         print("Qartal qanad calaraq ucur")

# class Teyyare:
#     def uc(self):
#         print("Teyyare muherrikle ucur")

# def goy_uzune_bax(obyekt):
#     obyekt.uc()

# qartal1 = Qartal()
# teyyare1 = Teyyare()

# goy_uzune_bax(qartal1)
# goy_uzune_bax(teyyare1)


# Task2
# class Personaj:
#     def __init__(self, ad, can):
#         self.ad = ad
#         self.can = can


# class Doyuscu(Personaj):
#     def hucum_et(self):
#         print(f"{self.ad} qilincla zerbe endirdi!")


# class Sehrbaz(Personaj):
#     def hucum_et(self):
#         print(f"{self.ad} alov topu atdi!")


# personaj1 = Doyuscu("Ali", 100)
# personaj2 = Sehrbaz("Elvin", 80)

# for personaj in [personaj1, personaj2]:
#     personaj.hucum_et()



# Task3
class Kitab:
    def __init__(self, ad, muellif):
        self.__ad = ad
        self.__muellif = muellif

    @property
    def ad(self):
        return self.__ad

    @ad.setter
    def ad(self, yeni_ad):
        if yeni_ad == "":
            print("Kitab adi bos ola bilmez!")
        else:
            self.__ad = yeni_ad

    @property
    def muellif(self):
        return self.__muellif

    @muellif.setter
    def muellif(self, yeni_muellif):
        self.__muellif = yeni_muellif

    @classmethod
    def str_ile_yarat(cls, ad, muellif):
        return cls(ad, muellif)


kitab1 = Kitab("Kitab1", "Muellif1")

print(kitab1.ad)
print(kitab1.muellif)

kitab1.ad = ""

kitab2 = Kitab.str_ile_yarat("Sefiller", "Viktor Huqo")

print(kitab2.ad)
print(kitab2.muellif)
