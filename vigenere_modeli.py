# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 3: Vigenère Şifreleme Modeli


def vigenere(metin: str, anahtar: str, yon: int = 1) -> str:
    """Metni Vigenère algoritmasıyla şifreler (yon=1) veya çözer (yon=-1).

    - Her harf anahtarın sıradaki harfi kadar kaydırılır (A=0, B=1, ...).
    - Anahtar harfleri yalnızca harf karşılaşıldığında ilerler.
    - Büyük/küçük harf durumu korunur, harf dışı karakterler aynen kalır.
    """
    if not anahtar or not anahtar.isalpha():
        raise ValueError("Anahtar boş olamaz ve yalnızca harflerden oluşmalıdır.")

    sonuc = ""
    anahtar_index = 0
    anahtar_uzunlugu = len(anahtar)

    for ch in metin:
        if ch.isalpha():
            anahtar_harfi = anahtar[anahtar_index % anahtar_uzunlugu].upper()
            kaydirma = ord(anahtar_harfi) - ord("A")
            anahtar_index += 1

            taban = ord("A") if ch.isupper() else ord("a")
            orijinal_konum = ord(ch) - taban
            yeni_konum = (orijinal_konum + yon * kaydirma) % 26
            sonuc += chr(taban + yeni_konum)
        else:
            sonuc += ch

    return sonuc
