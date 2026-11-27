# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 5: Hedefi Vur Oyunu Modeli (Tkinter içermez)

import math
import random


class OyunModeli:
    """Oyun mantığını, hedef koordinatlarını, puanı ve süreyi yöneten model sınıfı."""

    def __init__(self, yaricap: int = 20, toplam_sure: int = 30) -> None:
        """Puanı sıfırlar, süreyi (30 sn) ve hedef yarıçapını belirler."""
        self.puan = 0
        self.kalan_sure = toplam_sure
        self.yaricap = yaricap
        self.hedef_x = 200
        self.hedef_y = 150
        self.oyun_bitti = False

    def hedefi_tasi(self, canvas_genislik: int, canvas_yukseklik: int) -> None:
        """Hedefin merkez koordinatlarını tuval sınırları içinde rastgele yeni bir yere taşır."""
        kenar = self.yaricap + 10
        self.hedef_x = random.randint(kenar, canvas_genislik - kenar)
        self.hedef_y = random.randint(kenar, canvas_yukseklik - kenar)

    def isabet_mi(self, tiklama_x: float, tiklama_y: float) -> bool:
        """Tıklanan noktanın hedef dairesi içinde olup olmadığını math.hypot ile denetler.

        Formül: isabet <=> sqrt((x - x_h)^2 + (y - y_h)^2) <= r
        """
        mesafe = math.hypot(tiklama_x - self.hedef_x, tiklama_y - self.hedef_y)
        return mesafe <= self.yaricap

    def isabet_kaydet(self, canvas_genislik: int, canvas_yukseklik: int) -> None:
        """İsabet gerçekleştiğinde puanı 1 artırır ve hedefi yeni bir konuma taşır."""
        self.puan += 1
        self.hedefi_tasi(canvas_genislik, canvas_yukseklik)

    def saniye_ilerlet(self, canvas_genislik: int, canvas_yukseklik: int) -> bool:
        """Kalan süreyi 1 saniye azaltır ve hedefi yeni bir yere taşır.

        Süre biterse (0'a ulaşırsa) oyun_bitti durumuna geçer ve False döndürür.
        """
        if self.kalan_sure > 0:
            self.kalan_sure -= 1
            self.hedefi_tasi(canvas_genislik, canvas_yukseklik)

        if self.kalan_sure <= 0:
            self.oyun_bitti = True
            return False
        return True
