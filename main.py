
# 7-m
class Dokon:
    def __init__(self, nomi, kassa):
        self.nomi = nomi
        self.__kassa = kassa

    def sotuv(self, summa):
        self.__kassa += summa

    def harajat(self, summa):
        self.__kassa -= summa

    def info(self):
        print(f"Dokon: {self.nomi}")
        print(f"Kassa: {self.__kassa}")


d1 = Dokon("Mini Market", 10000)
d1.info()

d1.sotuv(5000)
d1.info()

d1.harajat(2000)
d1.info()


# 8-m
class Bak:
    def __init__(self, sigim, yoqilgi):
        self.sigim = sigim
        self.__yoqilgi = yoqilgi

    def quyish(self, litr):
        self.__yoqilgi += litr

    def sarflash(self, litr):
        self.__yoqilgi -= litr

    def info(self):
        print(f"Sig'im: {self.sigim}")
        print(f"Yoqilg'i: {self.__yoqilgi}")


b1 = Bak(50, 20)
b1.info()

b1.quyish(10)
b1.info()

b1.sarflash(5)
b1.info()
