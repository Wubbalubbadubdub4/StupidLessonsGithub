# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 1: Sıcaklık Dönüştürücü Modeli


class SicaklikModeli:
    """Celsius ve Fahrenheit sıcaklık birimleri arasındaki dönüşümleri hesaplayan model sınıfı."""

    @staticmethod
    def c_to_f(c: float) -> float:
        """Celsius değerini Fahrenheit değerine dönüştürür: F = C * 9/5 + 32"""
        return c * 9.0 / 5.0 + 32.0

    @staticmethod
    def f_to_c(f: float) -> float:
        """Fahrenheit değerini Celsius değerine dönüştürür: C = (F - 32) * 5/9"""
        return (f - 32.0) * 5.0 / 9.0
