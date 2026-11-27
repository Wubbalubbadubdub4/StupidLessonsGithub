# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 1: Sıcaklık Dönüştürücü GUI

import tkinter as tk
from tkinter import messagebox
from sicaklik_modeli import SicaklikModeli


class SicaklikDonusturucuGUI:
    """Sıcaklık dönüşümlerini grafiksel arayüzle sunan Tkinter sınıfı."""

    def __init__(self) -> None:
        """Pencereyi, girdi alanlarını, düğmeleri ve sonuç etiketini oluşturur (grid yerleşimi)."""
        self.p = tk.Tk()
        self.p.title("Sıcaklık Dönüştürücü")
        self.p.geometry("340x180")
        self.p.resizable(False, False)

        self.model = SicaklikModeli()

        # Giriş etiketi ve metin kutusu
        self.lbl_giris = tk.Label(self.p, text="Sıcaklık Değeri:", font=("Arial", 10))
        self.lbl_giris.grid(row=0, column=0, padx=12, pady=12, sticky="w")

        self.entry_deger = tk.Entry(self.p, font=("Arial", 10), width=16)
        self.entry_deger.grid(row=0, column=1, padx=12, pady=12)
        self.entry_deger.focus()

        # Dönüşüm düğmeleri
        self.btn_c_to_f = tk.Button(
            self.p,
            text="°C → °F",
            font=("Arial", 10, "bold"),
            width=12,
            command=self.hesapla_c_to_f,
        )
        self.btn_c_to_f.grid(row=1, column=0, padx=10, pady=8)

        self.btn_f_to_c = tk.Button(
            self.p,
            text="°F → °C",
            font=("Arial", 10, "bold"),
            width=12,
            command=self.hesapla_f_to_c,
        )
        self.btn_f_to_c.grid(row=1, column=1, padx=10, pady=8)

        # Sonuç etiketi
        self.lbl_sonuc = tk.Label(
            self.p,
            text="Sonuç burada görünecektir",
            font=("Arial", 11, "bold"),
            fg="#1E3A8A",
        )
        self.lbl_sonuc.grid(row=2, column=0, columnspan=2, padx=12, pady=16)

    def _girdi_al(self) -> float | None:
        """Kullanıcının girdiği değeri sayıya çevirir; geçersizse hata penceresi gösterir."""
        ham_metin = self.entry_deger.get().strip()
        try:
            deger = float(ham_metin)
            return deger
        except ValueError:
            messagebox.showerror("Geçersiz Girdi", "Lütfen geçerli bir sayı giriniz!")
            return None

    def hesapla_c_to_f(self) -> None:
        """Girilen Celsius değerini Fahrenheit'a dönüştürür ve sonucu iki ondalıklı yazar."""
        c = self._girdi_al()
        if c is not None:
            f = self.model.c_to_f(c)
            self.lbl_sonuc.config(text=f"{c:.2f} °C = {f:.2f} °F")

    def hesapla_f_to_c(self) -> None:
        """Girilen Fahrenheit değerini Celsius'a dönüştürür ve sonucu iki ondalıklı yazar."""
        f = self._girdi_al()
        if f is not None:
            c = self.model.f_to_c(f)
            self.lbl_sonuc.config(text=f"{f:.2f} °F = {c:.2f} °C")

    def baslat(self) -> None:
        """Tkinter ana olay döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = SicaklikDonusturucuGUI()
    uygulama.baslat()
