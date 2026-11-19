# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 19.11.2026
# Açıklama: Hafta 8 Laboratuvarı – Görev 1: E-posta Doğrulayıcı


def eposta_denetle(adres: str) -> str:
    """Verilen e-posta adresini kurallara göre denetleyip durum mesajı döndürür.

    Kurallar sırasıyla:
    1. Tam olarak bir @ karakteri olmalıdır (count).
    2. @ öncesi (kullanıcı adı) boş olmamalı ve yalnızca harf, rakam, '.', '_', '-' içermelidir (isalnum).
    3. Kullanıcı adı nokta ile başlayıp bitemez (startswith, endswith).
    4. Alan adında en az bir nokta olmalı, nokta ile başlayıp bitemez.
    5. Adres içinde ardışık nokta ('..') bulunamaz.
    """
    # 1. Tam olarak bir @ denetimi
    if adres.count("@") != 1:
        return "Tam olarak bir @ olmalı"

    # Konumların find ve dilimleme ile ayrılması
    at_konum = adres.find("@")
    kullanici = adres[:at_konum]
    alan_adi = adres[at_konum + 1:]

    # Kullanıcı adının boş olmaması denetimi
    if len(kullanici) == 0:
        return "Kullanıcı adı boş olamaz"

    # 2. Kullanıcı adı karakter denetimi (yalnızca harf, rakam, ., _, -)
    for ch in kullanici:
        if not (ch.isalnum() or ch == "." or ch == "_" or ch == "-"):
            return f"Geçersiz karakter: {repr(ch)}"

    # 3. Kullanıcı adının nokta ile başlayıp bitmemesi denetimi
    if kullanici.startswith(".") or kullanici.endswith("."):
        return "Nokta ile başlayamaz/bitemez"

    # 4. Alan adında en az bir nokta bulunması ve nokta ile başlayıp bitmemesi
    if alan_adi.count(".") < 1 or alan_adi.startswith(".") or alan_adi.endswith("."):
        return "Alan adı hatalı"

    # 5. Adres genelinde ardışık nokta ('..') bulunmaması
    if adres.find("..") != -1:
        return "Nokta ile başlayamaz/bitemez"

    # Alan adı geçerli karakter denetimi
    for ch in alan_adi:
        if not (ch.isalnum() or ch == "." or ch == "-"):
            return f"Geçersiz karakter: {repr(ch)}"

    return "Geçerli"


if __name__ == "__main__":
    ornekler = (
        "ece.yilmaz@nisantasi.edu.tr",
        "ece@@mail.com",
        "ece yilmaz@mail.com",
        ".ece@mail.com",
        "ece@mail",
    )
    for ornek in ornekler:
        print(f"{ornek:<30} {eposta_denetle(ornek)}")
