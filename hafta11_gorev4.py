# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 11.12.2026
# Açıklama: Hafta 11 Laboratuvarı – Görev 4: Sinema Salonu Koltuk Yönetimi

SIRA_HARFLERI = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def salon_olustur(sira_sayisi: int = 5, koltuk_sayisi: int = 8) -> list[list[str]]:
    """Belirtilen sıra ve koltuk sayısında tüm koltukları '.' (boş) olan salon matrisi döndürür."""
    return [["."] * koltuk_sayisi for _ in range(sira_sayisi)]


def kod_coz(kod: str, sira_sayisi: int = 5, koltuk_sayisi: int = 8) -> list[int] | None:
    """Koltuk kodunu (ör. 'C4') [satır, sütun] indekslerine çevirir; geçersizse None döndürür (okuyan)."""
    temiz = kod.strip().upper()
    if len(temiz) < 2:
        return None

    harfler = SIRA_HARFLERI[:sira_sayisi]
    satir = harfler.find(temiz[0])
    numara_metni = temiz[1:]

    if satir == -1 or not numara_metni.isdigit():
        return None

    sutun = int(numara_metni) - 1
    if sutun < 0 or sutun >= koltuk_sayisi:
        return None

    return [satir, sutun]


def koltuk_ayir(salon: list[list[str]], kod: str) -> str:
    """Koltuk uygunsa salonda 'X' olarak işaretler (değiştiren) ve durum mesajı döndürür."""
    if not salon or not salon[0]:
        return "Geçersiz salon"

    temiz = kod.strip().upper()
    konum = kod_coz(temiz, len(salon), len(salon[0]))
    if konum is None:
        return "Geçersiz koltuk"

    satir, sutun = konum
    if salon[satir][sutun] == "X":
        return f"{temiz} dolu"

    salon[satir][sutun] = "X"
    return f"{temiz} ayrıldı"


def koltuk_iptal(salon: list[list[str]], kod: str) -> str:
    """Dolu bir koltuğu salonda '.' olarak boşaltır (değiştiren) ve durum mesajı döndürür."""
    if not salon or not salon[0]:
        return "Geçersiz salon"

    temiz = kod.strip().upper()
    konum = kod_coz(temiz, len(salon), len(salon[0]))
    if konum is None:
        return "Geçersiz koltuk"

    satir, sutun = konum
    if salon[satir][sutun] == ".":
        return f"{temiz} zaten boş"

    salon[satir][sutun] = "."
    return f"{temiz} iptal edildi"


def plan_yazdir(salon: list[list[str]]) -> None:
    """Salon oturma planını sıra harfleri ve koltuk numaralarıyla yazdırır (okuyan)."""
    if not salon or not salon[0]:
        return

    sutun_sayisi = len(salon[0])
    print("   " + " ".join(str(j + 1) for j in range(sutun_sayisi)))
    for i in range(len(salon)):
        print(f"{SIRA_HARFLERI[i]}  " + " ".join(salon[i]))


def doluluk_bilgisi(salon: list[list[str]]) -> tuple[int, int, float]:
    """Salondaki (dolu_sayisi, toplam_koltuk, doluluk_yuzdesi) bilgisini döndürür (okuyan)."""
    if not salon or not salon[0]:
        return (0, 0, 0.0)

    toplam = sum(len(satir) for satir in salon)
    dolu = sum(satir.count("X") for satir in salon)
    oran = (dolu / toplam) * 100.0 if toplam > 0 else 0.0
    return (dolu, toplam, oran)


def en_bos_sira(salon: list[list[str]]) -> str:
    """En fazla boş koltuğa ('.') sahip sıranın harfini döndürür (okuyan)."""
    if not salon:
        return ""

    en_cok_bos = -1
    secilen_index = 0
    for i in range(len(salon)):
        bos = salon[i].count(".")
        if bos > en_cok_bos:
            en_cok_bos = bos
            secilen_index = i

    return SIRA_HARFLERI[secilen_index]


def durum_yazdir(salon: list[list[str]]) -> None:
    """Salonun doluluk oranını ve en boş sırasını yazdırır (okuyan)."""
    dolu, toplam, oran = doluluk_bilgisi(salon)
    print(f"Doluluk: {dolu}/{toplam} = %{oran:.1f}   En boş sıra: {en_bos_sira(salon)}")


def menu_calistir(salon: list[list[str]]) -> None:
    """Kullanıcıdan komut alarak sinema salonu menü döngüsünü çalıştırır."""
    while True:
        print("\n--- Sinema Salonu Menüsü ---")
        print("1. Koltuk ayır")
        print("2. Koltuk iptal et")
        print("3. Salon planını yazdır")
        print("4. Doluluk ve en boş sıra")
        print("0. Çıkış")

        secim = input("Seçiminiz: ").strip()
        if secim == "1":
            kod = input("Koltuk kodu (ör. C4): ")
            print(koltuk_ayir(salon, kod))
        elif secim == "2":
            kod = input("İptal edilecek koltuk kodu: ")
            print(koltuk_iptal(salon, kod))
        elif secim == "3":
            plan_yazdir(salon)
        elif secim == "4":
            durum_yazdir(salon)
        elif secim == "0":
            print("Çıkış yapıldı.")
            break
        else:
            print("Geçersiz menü seçimi.")


if __name__ == "__main__":
    sinema_salonu = salon_olustur(5, 8)
    menu_calistir(sinema_salonu)
