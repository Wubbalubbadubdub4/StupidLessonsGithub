# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 11.12.2026
# Açıklama: Hafta 11 Laboratuvarı – Görev 2: Genel Matris Çarpımı ve Birim Matris


def carp(A: list[list[int]], B: list[list[int]]) -> list[list[int]] | None:
    """r×n boyutlu A ve n×c boyutlu B matrislerini çarparak r×c matris döndürür (okuyan).

    Boyutlar çarpım için uyumsuzsa None döndürür.
    """
    if not A or not B or not A[0] or not B[0]:
        return None

    r = len(A)
    n = len(A[0])
    c = len(B[0])

    if n != len(B):
        return None

    C = [[0] * c for _ in range(r)]
    for i in range(r):
        for j in range(c):
            toplam = 0
            for k in range(n):
                toplam += A[i][k] * B[k][j]
            C[i][j] = toplam

    return C


def birim(n: int) -> list[list[int]]:
    """n×n boyutunda birim matris oluşturup döndürür."""
    if n <= 0:
        raise ValueError("Birim matris boyutu pozitif olmalıdır.")

    I = [[0] * n for _ in range(n)]
    for i in range(n):
        I[i][i] = 1
    return I


def yazdir(m: list[list[int]]) -> None:
    """Matrisi her sayı 3 karakterlik alanda hizalanacak şekilde yazdırır (okuyan)."""
    for satir in m:
        print(" ".join(f"{x:3}" for x in satir))


if __name__ == "__main__":
    # PDF örneği
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]

    print(f"carp(A, B) → {carp(A, B)}     carp(A, A) → {carp(A, A)}")
    print(f"carp(A, birim(3)) == A → {carp(A, birim(len(A[0]))) == A}")

    # Farklı boyutlu matris testi (3x2 ile 2x4 çarpımı)
    X = [[1, 2], [3, 4], [5, 6]]
    Y = [[2, 0, 1, 3], [1, 4, 2, 0]]
    XY = carp(X, Y)
    print("\n3x2 * 2x4 sonucu:")
    if XY is not None:
        yazdir(XY)
    print(f"carp(X, birim(2)) == X → {carp(X, birim(len(X[0]))) == X}")
