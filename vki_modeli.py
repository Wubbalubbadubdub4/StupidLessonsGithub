# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 2: Vücut Kitle İndeksi (VKİ) Modeli


class VkiModeli:
    """Kilo ve boy bilgilerine göre VKİ değerini ve sağlık durumunu hesaplayan model sınıfı."""

    def __init__(self, kilo: float, boy_cm: float) -> None:
        """Kilo (kg) ve boy (cm) değerleriyle modeli başlatır."""
        if kilo <= 0 or boy_cm <= 0:
            raise ValueError("Kilo ve boy değerleri pozitif olmalıdır.")
        self.kilo = kilo
        self.boy_cm = boy_cm

    def vki_hesapla(self) -> float:
        """VKİ değerini hesaplar: kilo / (boy_m ** 2)"""
        boy_m = self.boy_cm / 100.0
        return self.kilo / (boy_m ** 2)

    def durum_ve_renk(self) -> tuple[str, str]:
        """VKİ değerine göre sağlık durumu metnini ve ilişkili arayüz rengini döndürür.

        - Zayıf (< 18.5): mavi ('blue')
        - Normal (18.5 - 24.99): yeşil ('green')
        - Fazla kilolu (25.0 - 29.99): turuncu ('orange')
        - Obez (>= 30.0): kırmızı ('red')
        """
        v = self.vki_hesapla()
        if v < 18.5:
            return ("Zayıf", "blue")
        elif v < 25.0:
            return ("Normal", "green")
        elif v < 30.0:
            return ("Fazla kilolu", "orange")
        else:
            return ("Obez", "red")
