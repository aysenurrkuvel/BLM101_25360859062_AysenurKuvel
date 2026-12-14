
# Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

**Ders:** BLM101 Bilgisayar Mühendisliğine Giriş  
**Proje:** 3. Proje – Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler  
**Öğrenci:** Ayşenur Kuvel  
**Öğrenci No:** 25360859062

## Proje Ne Yapıyor?

Program, bir telefonun 8 özelliğinin açık ya da kapalı olduğunu tek bir 8-bitlik sayının içinde tutar. Sayının her biti bir özelliği temsil eder: bit `1` ise özellik açık, `0` ise kapalıdır.

- **Bit 0:** Güç
- **Bit 1:** Wi-Fi
- **Bit 2:** Bluetooth
- **Bit 3:** Kamera
- **Bit 4:** Mikrofon
- **Bit 5:** GPS
- **Bit 6:** Uçak Modu
- **Bit 7:** Bildirimler

Program başladığında bütün özellikler kapalıdır, yani durum `00000000` olur.

## Nasıl Çalıştırılır?

Program Python 3 kullanılarak hazırlanmıştır. Ek bir kütüphane gerektirmez.

Python dosyasının bulunduğu klasörde terminal açılarak aşağıdaki komut çalıştırılır:

```bash
python bit_maskeleme.py
```

Program açıldığında bir işlem menüsü gelir:

1. Özellik Aç
2. Özellik Kapat
3. Özellik Tersine Çevir
4. Çıkış

Kullanıcı yapmak istediği işlemi seçtikten sonra 0 ile 7 arasında bir bit numarası girer.

## Nasıl Çalışıyor?

Sayının içindeki tek bir bite işlem yapabilmek için önce o bitin **maskesi** oluşturulur. Maske, sadece istenen biti 1 olan bir sayıdır ve 1 sayısının sola kaydırılmasıyla elde edilir.

Örneğin Kamera bit 3'te olduğu için maskesi `1 << 3`, yani `00001000` olur.

- **Açmak için OR kullanılır:** `durum = durum | maske`. Seçilen bit 1 yapılır.
- **Kapatmak için NOT ve AND kullanılır:** `durum = durum & ~maske`. Seçilen bit 0 yapılır.
- **Tersine çevirmek için XOR kullanılır:** `durum = durum ^ maske`. Bit 1 ise 0, 0 ise 1 olur.
- **Okumak için AND kullanılır:** `durum & (1 << i)`. Seçilen bitin açık veya kapalı olduğu kontrol edilir.

**Örnek:** Program `00000000` ile başlar. Kamera açılınca durum `00001000`, ardından Wi-Fi açılınca `00001010` olur. Kamera kapatılınca durum `00000010` olur.

## Kodun Yapısı

Kod iki temel fonksiyondan oluşur:

- `durum_goster(durum, ozellikler)` mevcut durumu 8 bitlik ikilik gösterime çevirir ve özellikleri açık veya kapalı olarak listeler.
- `ozellik_islem(durum, secim, islem)` kullanıcının seçtiği özelliği açar, kapatır veya tersine çevirir.

Programın sonundaki `while True` döngüsü menüyü ekranda tutar ve kullanıcı çıkış seçeneğini seçene kadar devam eder.

`break` komutu programın sonlandırılmasını sağlar. `return durum` ise işlem sonrasında güncellenen durum bilgisini ana programa geri gönderir.

Ayrıca kullanıcı 0 ile 7 dışında bir bit numarası girerse program bunu kontrol eder ve uyarı verir.

## Kullanılan Python Konuları

- Değişkenler ve listeler
- Fonksiyonlar
- For ve While döngüleri
- If-elif-else koşul yapıları
- Input ve Print komutları
- Break ve Return komutları
- Bitwise OR, AND, NOT ve XOR işlemleri
- Bit kaydırma (Left Shift) işlemi

