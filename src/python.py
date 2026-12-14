ozellikler = [
    "Guc",
    "Wi- Fi",
    "Bluetooth",
    "Kamera",
    "Mikrofon",
    "GPS",
    "Ucak Modu",
    "Bildirimler"
            ]
durum = 0
def durum_goster(durum, ozellikler):
    ikilik = ""
    for i in range(7, -1, -1): #buradan 7 den 0 a kadar sırasıyla bitleri kontrol ediyoruz
        if durum & (1 << i):   #bu satırda durum değişkeninin i. bitini kontrol ediyoruz. Eğer i. bit 1 ise, ikilik değişkenine "1" ekliyoruz, aksi takdirde "0" ekliyoruz.
            ikilik = ikilik + "1" 
        else:
            ikilik = ikilik + "0"
    print("\nGuncel ikilik durum:", ikilik)
    print("\n--- OZELLIK TABLOSU ---")
    for i in range(8):
        if durum & (1 << i): 
            print(ozellikler[i], ": ACIK") #i. indisli ozellik acik ise ekrana yazdiriyoruz.
        else:
            print(ozellikler[i], ": KAPALI") #i. indisli ozellik kapali ise ekrana yazdiriyoruz.

def ozellik_islem(durum, secim, islem):
    if secim >= 0 and secim < 8: #secim 0-7 arasinda ise ozellik islemi yapilabilir.
        maske = 1 << secim
        if islem == "1":
            durum = durum | maske  #özelliği acmak icin bitwise OR islemi kullanıyoruz.
            print("Secilen ozellik acildi.")
        elif islem == "2":
            durum = durum & ~maske #özelliği kapatmak icin bitwise AND ve NOT islemini sırasıyla kullanıyoruz.
            print("Secilen ozellik kapatildi.")
        elif islem == "3":
            durum = durum ^ maske #özelliği tersine çevirmek icin bitwise XOR islemi kullanıyoruz.
            print("Secilen ozellik tersine cevrildi.")
        else:
            print("Hatali islem secimi yaptiniz. Lutfen 1, 2 veya 3 giriniz.")
    else:
        print("Hatali secim yaptiniz. Lutfen 0-7 arasinda bir sayi giriniz.")
    return durum

print("---SANAL DONANIM DURUM PANELI---")
durum_goster(durum, ozellikler) #işlem sonunda çıkış yapmama kosuluyla durum_goster fonksiyonunu çağırıyoruz ve mevcut durumu ekrana yazdırıyoruz.

while True:
    print("\n--- ISLEM MENUSU ---")
    print("1- Ozellik AC")
    print("2- Ozellik KAPAT")
    print("3- Ozellik TERSINE CEVIR")
    print("4- CIKIS")

    islem = input("\nYapmak istediginiz islemi seciniz (1-4): ")

    if islem == "4":
        print("Programdan cikis yaptiniz.")
        break

    elif islem == "1" or islem == "2" or islem == "3":
        print("\n--- OZELLIKLER ---") #özellik menüsü üçünde de olduğu için ortak bir menü oluşturduk.
        for i in range(8):
            print(i, "-", ozellikler[i]) #for döngüsü ile 0-7 arasındaki tüm özellikleri indisleri sırasıyla ekrana yazdırıyoruz.

        secim = int(input("Islem yapmak istediginiz bit numarasini giriniz (0-7): ")) #kullanıcıdan 0-7 arasında bir bit numarası alıyoruz.

        durum = ozellik_islem(durum, secim, islem) #fonsiyonu çağırıyoruz ve durum değişkenini güncelliyoruz. 
        durum_goster(durum, ozellikler) #işlemi bitirdikten sonra fonksiyonu çağırarak güncel durumu ekrana yazdırıyoruz.
    else:
        print("Hatali secim yaptiniz. Lutfen 1-4 arasinda bir sayi giriniz.")
