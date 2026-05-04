# 0-misol
class Ota:
    def __init__(self, fulname):
        self.fulname = fulname
        self.__money = 0

    def pul_solish(self,toza_pul):
        self.__money += toza_pul


    def info(self):
        print(f"Egasi: {self.fulname}")
        print(f"Puli: {self.__money}")

o1 = Ota("Aliyev Vali")
o1.info()

# 1-m
class Kitob:
    def __init__(self, nomi, narx):
        self.nomi = nomi
        self.__narxi = narx

    def chegirma(self, qiymat):
        self.__narxi -= qiymat

    def info(self):
        print(f"Kitob nomi: {self.nomi}")
        print(f"Kitob narxi: {self.__narxi}")

k1 = Kitob("Binafsha shulasi", 95000)
k1.chegirma(15000)
k1.info()

# 2-m
class Talaba:
    def __init__(self, fulname, ball):
        self.fulname = fulname
        self.__ball = ball

    def ball_qosh(self, qiymat):
        self.__ball += qiymat

    def info(self):
        print(f"Talabaning ismi: {self.fulname}")
        print(f"Talabaning balli: {self.__ball}")

t1 = Talaba("Aliyev Vali", 179)
t1.ball_qosh(10)
t1.info()

# 3-m
class BankHisob:
    def __init__(self, egasi, __balans):
        self.egasi = egasi
        self.__balans = __balans

    def pul_qosh(self,summa):
        self.__balans += summa

    def pul_yech(self, summa):
        self.__balans -= summa

    def info(self):
        print(f"Egasi: {self.egasi}")
        print(f"Balansi: {self.__balans}")

b1 = BankHisob("Nasiba", 30000)
b1.pul_qosh(100)
b1.pul_yech(80)
b1.info()

# 4-m
class Telefon:
    def __init__(self, model, batareya):
        self.model = model
        self.__batareya = batareya

    def zaryad_qil(self, foiz):
        self.__batareya += foiz

    def foydalan(self, foiz):
        self.__batareya -= foiz

    def info(self):
        print(f"Modeli: {self.model}")
        print(f"Batareyasi: {self.__batareya}")

t1 = Telefon("iPhone", 80)
t1.zaryad_qil(20)
t1.foydalan(15)
t1.info()

# 5-m
class Avtomobil:
    def __init__(self, model, tezlik):
        self.model = model
        self.__tezlik = tezlik

    def tezlashtir(self, qiymat):
        self.__tezlik += qiymat

    def sekinlashtir(self,qiymat):
        self.__tezlik -= qiymat

    def info(self):
        print(f"Modeli: {self.model}")
        print(f"Tezliki: {self.__tezlik}")

a1 = Avtomobil("Malibu", 200)
a1.tezlashtir(80)
a1.sekinlashtir(20)
a1.info()

# 6-m
class Ishchi:
    def __init__(self, fullname, oylik):
        self.fullname = fullname
        self.__oylik = oylik

    def oshirish(self, qiymat):
        self.__oylik += qiymat

    def kamaytir(self, qiymat):
        self.__oylik -= qiymat

    def info(self):
        print(f"Ismi: {self.fullname}")
        print(f"Oylik: {self.__oylik}")

i1 = Ishchi("Nasiba", 10000000)
i1.oshirish(500000)
i1.kamaytir(20000)
i1.info()

# 7-m
class Dokon :
    def __init__(self, nomi, __kassa):
        self.nomi = nomi
        self.__kassa = __kassa

    def sotuv(self, summa):
        self.__kassa += summa

    def harajat(self, summa):
        self.__kassa -= summa

    def info(self):
        print(f"Dokon nomi: {self.nomi}")
        print(f"Kassadagi pullar: {self.__kassa}")

i1 = Dokon ("Nasiba", 100000000)
i1.sotuv(500000)
i1.harajat(20000)
i1.info()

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
        print(f"sigimi: {self.sigim}")
        print(f"yoqilgi: {self.__yoqilgi}")

i1 = Bak  (10, 4)
i1.quyish(6 )
i1.sarflash(5)
i1.info()

# 9-m
class Kurs:
    def __init__(self, nomi, student_soni):
        self.nomi = nomi
        self.__student_soni = student_soni

    def qoshish(self,):
        self.__student_soni+= 1

    def ayirish(self, ):
        self.__student_soni -= 1

    def info(self):
        print(f"nomi: {self.nomi}")
        print(f"student_soni: {self.__student_soni}")

i1 = Kurs  ("Nasiba", 40)
i1.qoshish()
i1.ayirish()
i1.info()

# 10-m
class Stadion:
    def __init__(self, nomi, muxlislar):
        self.nomi = nomi
        self.muxlislar = muxlislar

    def kirish(self, n):
        self.muxlislar += n
        print(f"{n} ta muxlis kirdi")

    def chiqish(self, n):
        self.muxlislar -= n
        print(f"{n} ta muxlis chiqdi")

    def info(self):
        print("Stadion:", self.nomi)
        print("Muxlislar soni:", self.muxlislar)


s = Stadion("Bunyodkor", 5000)
s.kirish(200)
s.chiqish(100)
s.info()

# 11-m
class Kompyuter:
    def __init__(self, nomi, xotira):
        self.nomi = nomi
        self.xotira = xotira

    def yuklash(self, gb):
        self.xotira -= gb
        print(f"{gb}GB joy egalladi")

    def ochirish(self, gb):
        self.xotira += gb
        print(f"{gb}GB joy bo‘shadi")

    def info(self):
        print("Kompyuter:", self.nomi)
        print("Bo‘sh xotira:", self.xotira, "GB")


k = Kompyuter("HP", 256)
k.yuklash(50)
k.ochirish(20)
k.info()

# 12-m
class Kino:
    def __init__(self, nomi, reyting):
        self.nomi = nomi
        self.reyting = reyting
        self.soni = 1

    def baho_qosh(self, baho):
        self.reyting += baho
        self.soni += 1
        print("Yangi baho qo‘shildi")

    def info(self):
        print("Kino:", self.nomi)
        print("O‘rtacha reyting:", self.reyting / self.soni)

kino = Kino("Avatar", 5)
kino.baho_qosh(4)
kino.baho_qosh(5)
kino.info()
