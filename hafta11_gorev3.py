# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 11.12.2026
# Açıklama: Hafta 11 Laboratuvarı – Görev 3: Sihirli Kare ve Siyam Yöntemi


def sihirli_mi(m: list[list[int]]) -> bool:
    """n×n matrisin 1..n^2 sayılarını tekil içerdiğini ve tüm hat toplamlarının eşit olduğunu sınar (okuyan)."""
    if not m:
        return False

    n = len(m)
    for satir in m:
        if len(satir) != n:
            return False

    # 1..n^2 sayılarının her birinin tam bir kez geçip geçmediğini kontrol et
    elemanlar = [m[i][j] for i in range(n) for j in range(n)]
    if sorted(elemanlar) != list(range(1, n * n + 1)):
        return False

    hedef = n * (n * n + 1) // 2

    # Satır ve sütun toplamları
    for i in range(n):
        if sum(m[i]) != hedef:
            return False
        if sum(m[r][i] for r in range(n)) != hedef:
            return False

    # Ana köşegen ve ters köşegen toplamları
    ana_kosegen = sum(m[i][i] for i in range(n))
    ters_kosegen = sum(m[i][n - 1 - i] for i in range(n))
    return ana_kosegen == hedef and ters_kosegen == hedef


def siyam(n: int) -> list[list[int]]:
    """Tek boyutlu n×n sihirli kareyi Siyam yöntemiyle oluşturup döndürür."""
    if n <= 0 or n % 2 == 0:
        raise ValueError("Siyam yöntemi için n pozitif bir tek tam sayı olmalıdır.")

    kare = [[0] * n for _ in range(n)]
    satir = 0
    sutun = n // 2

    for sayi in range(1, n * n + 1):
        kare[satir][sutun] = sayi
        yeni_satir = (satir - 1) % n
        yeni_sutun = (sutun + 1) % n

        if kare[yeni_satir][yeni_sutun] != 0:
            satir = (satir + 1) % n
        else:
            satir = yeni_satir
            sutun = yeni_sutun

    return kare


def yazdir(m: list[list[int]]) -> None:
    """Sihirli kareyi hizalı şekilde ekrana yazdırır (okuyan)."""
    for satir in m:
        print(" ".join(f"{x:3}" for x in satir))


if __name__ == "__main__":
    ornek_3 = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    print(f"sihirli_mi({ornek_3}) → {sihirli_mi(ornek_3)}")

    k5 = siyam(5)
    print("\nsiyam(5):")
    yazdir(k5)
    print(f"sihirli_mi(siyam(5)) → {sihirli_mi(k5)}, sabit: {sum(k5[0])}")

    # Farklı boyut testi (n=3 ve n=7) ve geçersiz kare kontrolü
    k3 = siyam(3)
    k7 = siyam(7)
    bozuk = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(f"sihirli_mi(siyam(3)) → {sihirli_mi(k3)}, sabit: {sum(k3[0])}")
    print(f"sihirli_mi(siyam(7)) → {sihirli_mi(k7)}, sabit: {sum(k7[0])}")
    print(f"sihirli_mi(bozuk) → {sihirli_mi(bozuk)}")
