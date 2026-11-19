# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 19.11.2026
# Açıklama: Hafta 8 Laboratuvarı – Görev 3: Vigenère Şifresi


def vigenere(metin: str, anahtar: str, yon: int = 1) -> str:
    """Metni Vigenère algoritmasıyla şifreler (yon=1) veya çözer (yon=-1).

    - Her harf anahtarın sıradaki harfi kadar kaydırılır (A=0, B=1, ...).
    - Anahtar harfleri yalnızca harf karşılaşıldığında ilerler (j % len(anahtar)).
    - Büyük/küçük harf durumu korunur, harf dışı karakterler aynen kalır.
    """
    if not anahtar:
        raise ValueError("Anahtar kelime boş olamaz.")

    sonuc = ""
    anahtar_index = 0
    anahtar_uzunlugu = len(anahtar)

    for ch in metin:
        if ch.isalpha():
            # Anahtarın sıradaki harfini alıp kaydırma miktarını hesaplama (A=0 ... Z=25)
            anahtar_harfi = anahtar[anahtar_index % anahtar_uzunlugu].upper()
            kaydirma = ord(anahtar_harfi) - ord("A")
            anahtar_index += 1

            # Harfin büyük/küçük durumuna göre temel ASCII kodunu belirleme
            taban = ord("A") if ch.isupper() else ord("a")
            orijinal_konum = ord(ch) - taban

            # Şifreleme/çözme formülü: C_i = (P_i + yon * K_j) mod 26
            yeni_konum = (orijinal_konum + yon * kaydirma) % 26
            sonuc += chr(taban + yeni_konum)
        else:
            # Harf olmayan boşluk, noktalama gibi karakterler aynen korunur
            sonuc += ch

    return sonuc


if __name__ == "__main__":
    metin = "Attack at dawn"
    anahtar = "LEMON"
    sifreli = vigenere(metin, anahtar, yon=1)
    cozulmus = vigenere(sifreli, anahtar, yon=-1)

    print(f'vigenere("{metin}", "{anahtar}")        → {sifreli}')
    print(f'vigenere("{sifreli}", "{anahtar}", -1)    → {cozulmus}')
