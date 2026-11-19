# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 19.11.2026
# Açıklama: Hafta 8 Laboratuvarı – Görev 5: Türkçe Kelime Sınıfı (TrKelime)


class TrKelime:
    """Türkçe alfabe sıralamasını ve özel metotları destekleyen kelime sınıfı."""

    ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"

    def __init__(self, metin: object) -> None:
        """Kelimedeki harfleri Türkçe kurallara uygun olarak (I→ı, İ→i) küçük harfe dönüştürür."""
        ham_metin = metin.metin if isinstance(metin, TrKelime) else str(metin)
        kucuk_metin = ""
        for ch in ham_metin:
            if ch == "I":
                kucuk_metin += "ı"
            elif ch == "İ":
                kucuk_metin += "i"
            else:
                kucuk_metin += ch.lower()
        self.metin = kucuk_metin

    def __str__(self) -> str:
        """Kelimenin metin temsilini döndürür."""
        return self.metin

    def __repr__(self) -> str:
        """Nesnenin teknik temsilini döndürür."""
        return f"TrKelime('{self.metin}')"

    def __len__(self) -> int:
        """Kelimenin karakter uzunluğunu döndürür."""
        return len(self.metin)

    def __getitem__(self, index: int) -> str:
        """Verilen indeksteki karakteri döndürür."""
        return self.metin[index]

    def __contains__(self, item: object) -> bool:
        """Alt kelimenin mevcut kelimede bulunup bulunmadığını Türkçe küçük harf kurallarıyla denetler."""
        alt_ham = item.metin if isinstance(item, TrKelime) else str(item)
        alt_kucuk = ""
        for ch in alt_ham:
            if ch == "I":
                alt_kucuk += "ı"
            elif ch == "İ":
                alt_kucuk += "i"
            else:
                alt_kucuk += ch.lower()
        return alt_kucuk in self.metin

    def __eq__(self, other: object) -> bool:
        """İki kelimenin Türkçe küçük harf eşdeğerliğini sınar."""
        if isinstance(other, TrKelime):
            return self.metin == other.metin
        elif isinstance(other, str):
            return self.metin == TrKelime(other).metin
        return False

    def __lt__(self, other: object) -> bool:
        """Kelimeleri Türkçe alfabeye göre (ALFABE.find) karşılaştırır.

        Biri diğerinin ön ekiyse daha kısa olan kelime küçük kabul edilir.
        """
        o_metin = other.metin if isinstance(other, TrKelime) else TrKelime(str(other)).metin
        min_uzunluk = min(len(self.metin), len(o_metin))

        for i in range(min_uzunluk):
            c1 = self.metin[i]
            c2 = o_metin[i]
            if c1 != c2:
                p1 = self.ALFABE.find(c1)
                p2 = self.ALFABE.find(c2)
                # Karakterler alfabede bulunuyorsa Türkçe sıraya göre kıyaslama
                if p1 != -1 and p2 != -1:
                    return p1 < p2
                # Alfabede olmayan özel karakterler için standart sıra
                return c1 < c2

        # Biri diğerinin ön ekiyse kısa olan küçüktür
        return len(self.metin) < len(o_metin)

    def buyuk(self) -> str:
        """Kelimeyi Türkçe büyük harf kurallarına uygun biçimde (ı→I, i→İ) büyütür."""
        sonuc = ""
        for ch in self.metin:
            if ch == "i":
                sonuc += "İ"
            elif ch == "ı":
                sonuc += "I"
            else:
                sonuc += ch.upper()
        return sonuc


if __name__ == "__main__":
    ciftler = (
        ("çay", "dağ"),
        ("ılık", "iğne"),
        ("ördek", "pasta"),
    )
    for k1, k2 in ciftler:
        tr_karsilastir = TrKelime(k1) < TrKelime(k2)
        py_karsilastir = k1 < k2
        print(f"{k1:<6} < {k2:<10} Türkçe: {tr_karsilastir!s:<6} Python str: {py_karsilastir!s}")

    print(f'TrKelime("Işık") == TrKelime("ışık") → {TrKelime("Işık") == TrKelime("ışık")}')

    k = TrKelime("İSTANBUL")
    print(f'k = TrKelime("İSTANBUL") → {k}    len(k) → {len(k)}')
    print(f'"tan" in k → {"tan" in k}                       k.buyuk() → {k.buyuk()}')
