# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 19.11.2026
# Açıklama: Hafta 8 Laboratuvarı – Görev 4: Kesir Sınıfı v2

import math


class Kesir:
    """Rasyonel sayıları temsil eden ve özel aritmetik/karşılaştırma metotlarını içeren sınıf."""

    def __init__(self, pay: int, payda: int = 1) -> None:
        """Kesri başlatır, paydayı kontrol eder ve en sade haline getirir."""
        if payda == 0:
            raise ZeroDivisionError("Payda sıfır olamaz!")

        # Payda negatifse işareti paya aktarma
        if payda < 0:
            pay = -pay
            payda = -payda

        # EBOB yardımıyla kesri en sade haline getirme
        ebob = math.gcd(abs(pay), abs(payda))
        self.pay = pay // ebob
        self.payda = payda // ebob

    def __str__(self) -> str:
        """Kesrin metin temsilini döndürür; payda 1 ise yalnızca payı gösterir."""
        if self.payda == 1:
            return str(self.pay)
        return f"{self.pay}/{self.payda}"

    def __format__(self, format_spec: str) -> str:
        """Biçimlendirilmiş dize desteği sağlar."""
        return format(str(self), format_spec)

    def __repr__(self) -> str:
        """Nesnenin yeniden oluşturulabilir biçimini döndürür."""
        return f"Kesir({self.pay}, {self.payda})"

    def __add__(self, other: "Kesir") -> "Kesir":
        """İki kesri toplayıp yeni ve sade bir Kesir nesnesi döndürür."""
        yeni_pay = self.pay * other.payda + other.pay * self.payda
        yeni_payda = self.payda * other.payda
        return Kesir(yeni_pay, yeni_payda)

    def __sub__(self, other: "Kesir") -> "Kesir":
        """İki kesri çıkarıp yeni ve sade bir Kesir nesnesi döndürür."""
        yeni_pay = self.pay * other.payda - other.pay * self.payda
        yeni_payda = self.payda * other.payda
        return Kesir(yeni_pay, yeni_payda)

    def __mul__(self, other: "Kesir") -> "Kesir":
        """İki kesri çarpıp yeni ve sade bir Kesir nesnesi döndürür."""
        return Kesir(self.pay * other.pay, self.payda * other.payda)

    def __truediv__(self, other: "Kesir") -> "Kesir":
        """İki kesri bölüp yeni ve sade bir Kesir nesnesi döndürür."""
        if other.pay == 0:
            raise ZeroDivisionError("Sıfıra bölme hatası!")
        return Kesir(self.pay * other.payda, self.payda * other.pay)

    def __eq__(self, other: object) -> bool:
        """Çapraz çarpım yöntemiyle iki kesrin eşitliğini sınar."""
        if not isinstance(other, Kesir):
            return False
        return self.pay * other.payda == other.pay * self.payda

    def __lt__(self, other: "Kesir") -> bool:
        """Çapraz çarpım yöntemiyle küçük olma durumunu sınar."""
        return self.pay * other.payda < other.pay * self.payda

    def __le__(self, other: "Kesir") -> bool:
        """Çapraz çarpım yöntemiyle küçük veya eşit olma durumunu sınar."""
        return self.pay * other.payda <= other.pay * self.payda

    def __float__(self) -> float:
        """Kesri kayan noktalı sayıya (float) çevirir."""
        return self.pay / self.payda


if __name__ == "__main__":
    # (a) Döngüyle çarpım hesabı: ∏_{n=2}^{10} (1 - 1/n)
    bir = Kesir(1, 1)
    carpim = Kesir(1, 1)
    for n in range(2, 11):
        carpim = carpim * (bir - Kesir(1, n))

    # (b) 3/7, 5/12, 2/5, 4/9, 3/8 arasından en büyüğünü yalnızca < kullanarak bulma
    # Liste veya sözlük kullanılmadan değişkenlerle karşılaştırma yapılmıştır
    k1 = Kesir(3, 7)
    k2 = Kesir(5, 12)
    k3 = Kesir(2, 5)
    k4 = Kesir(4, 9)
    k5 = Kesir(3, 8)

    en_buyuk = k1
    if en_buyuk < k2:
        en_buyuk = k2
    if en_buyuk < k3:
        en_buyuk = k3
    if en_buyuk < k4:
        en_buyuk = k4
    if en_buyuk < k5:
        en_buyuk = k5

    print(f"Çarpım: {carpim:<12} En büyük: {en_buyuk}")
    print(f"Kesir(6, 8) == Kesir(3, 4) → {Kesir(6, 8) == Kesir(3, 4)}     Kesir(3, 4) / Kesir(3, 8) → {Kesir(3, 4) / Kesir(3, 8)}")
