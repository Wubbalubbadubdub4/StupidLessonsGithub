# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Bonus Görev: Kesir Hesap Makinesi Modeli

import math


class KesirModeli:
    """Rasyonel sayıları temsil eden ve temel dört işlemi yapan model sınıfı."""

    def __init__(self, pay: int, payda: int = 1) -> None:
        """Pay ve paydayı alır, sadeleştirir; payda 0 ise hata fırlatır."""
        if payda == 0:
            raise ZeroDivisionError("Payda sıfır olamaz!")

        if payda < 0:
            pay = -pay
            payda = -payda

        ebob = math.gcd(abs(pay), abs(payda))
        self.pay = pay // ebob
        self.payda = payda // ebob

    def __str__(self) -> str:
        """Sade kesir metin karşılığını döndürür."""
        if self.payda == 1:
            return str(self.pay)
        return f"{self.pay}/{self.payda}"

    def __add__(self, other: "KesirModeli") -> "KesirModeli":
        """Toplama işlemi."""
        yeni_pay = self.pay * other.payda + other.pay * self.payda
        yeni_payda = self.payda * other.payda
        return KesirModeli(yeni_pay, yeni_payda)

    def __sub__(self, other: "KesirModeli") -> "KesirModeli":
        """Çıkarma işlemi."""
        yeni_pay = self.pay * other.payda - other.pay * self.payda
        yeni_payda = self.payda * other.payda
        return KesirModeli(yeni_pay, yeni_payda)

    def __mul__(self, other: "KesirModeli") -> "KesirModeli":
        """Çarpma işlemi."""
        return KesirModeli(self.pay * other.pay, self.payda * other.payda)

    def __truediv__(self, other: "KesirModeli") -> "KesirModeli":
        """Bölme işlemi."""
        if other.pay == 0:
            raise ZeroDivisionError("Sıfıra bölme hatası!")
        return KesirModeli(self.pay * other.payda, self.payda * other.pay)
