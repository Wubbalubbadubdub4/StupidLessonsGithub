# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 19.11.2026
# Açıklama: Hafta 8 Laboratuvarı – Görev 2: Taban Dönüştürücü

RAKAM = "0123456789ABCDEF"


def onluktan(n: int, taban: int) -> str:
    """Onluk tabandaki pozitif veya sıfır tam sayıyı verilen tabana (2–16) çevirir.

    Kalanlar RAKAM[n % taban] kullanılarak metnin başına eklenir.
    0 sayısı için doğrudan '0' döndürülür.
    """
    if taban < 2 or taban > 16:
        raise ValueError("Taban 2 ile 16 arasında olmalıdır.")

    if n == 0:
        return "0"

    sonuc = ""
    sayi = abs(n)
    while sayi > 0:
        kalan = sayi % taban
        sonuc = RAKAM[kalan] + sonuc
        sayi //= taban

    if n < 0:
        sonuc = "-" + sonuc

    return sonuc


def onluga(metin: str, taban: int) -> int:
    """Verilen tabandaki metni Horner yöntemiyle onluk tabana çevirir.

    Küçük harf girdiler de büyük harfe dönüştürülerek kabul edilir.
    """
    if taban < 2 or taban > 16:
        raise ValueError("Taban 2 ile 16 arasında olmalıdır.")

    sonuc = 0
    metin_temiz = metin.strip().upper()

    for ch in metin_temiz:
        deger = RAKAM.find(ch)
        if deger == -1 or deger >= taban:
            raise ValueError(f"'{ch}' karakteri {taban} tabanında geçerli değildir.")
        # Horner yöntemi: sonuc = sonuc * taban + basamak_değeri
        sonuc = sonuc * taban + deger

    return sonuc


if __name__ == "__main__":
    sayi = 2026
    ikilik = onluktan(sayi, 2)
    sekizlik = onluktan(sayi, 8)
    onaltilik = onluktan(sayi, 16)
    print(f"{sayi} → ikilik {ikilik} · sekizlik {sekizlik} · onaltılık {onaltilik}")

    d_16 = onluga("7ea", 16)
    d_2 = onluga("11111101010", 2)
    d_8 = onluga("3752", 8)
    print(f"onluga(\"7ea\", 16) = onluga(\"11111101010\", 2) = onluga(\"3752\", 8) = {d_16}")
