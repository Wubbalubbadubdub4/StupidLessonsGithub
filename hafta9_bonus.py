# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Bonus Görev: Kesir Hesap Makinesi GUI

import tkinter as tk
from tkinter import messagebox
from kesir_modeli import KesirModeli


class KesirHesapMakinesiGUI:
    """İki kesir üzerinde dört işlem yapan ve sonucu sade kesir gösteren Tkinter arayüzü."""

    def __init__(self) -> None:
        """Pencere bileşenlerini, girdi kutularını ve işlem düğmelerini oluşturur."""
        self.p = tk.Tk()
        self.p.title("Kesir Hesap Makinesi")
        self.p.geometry("380x280")
        self.p.resizable(False, False)

        # -------------------------------------------------------------------
        # 1. Kesir Giriş Alanları (Grid yerleşimi)
        # -------------------------------------------------------------------
        # Kesir 1
        self.lbl_k1 = tk.Label(self.p, text="1. Kesir (Pay / Payda):", font=("Arial", 10, "bold"))
        self.lbl_k1.grid(row=0, column=0, columnspan=3, padx=12, pady=(12, 4), sticky="w")

        self.entry_pay1 = tk.Entry(self.p, width=6, font=("Arial", 11), justify="center")
        self.entry_pay1.grid(row=1, column=0, padx=(12, 4), pady=4)
        self.entry_pay1.insert(0, "3")

        self.lbl_bolu1 = tk.Label(self.p, text="/", font=("Arial", 12, "bold"))
        self.lbl_bolu1.grid(row=1, column=1, padx=2, pady=4)

        self.entry_payda1 = tk.Entry(self.p, width=6, font=("Arial", 11), justify="center")
        self.entry_payda1.grid(row=1, column=2, padx=(4, 12), pady=4)
        self.entry_payda1.insert(0, "4")

        # Kesir 2
        self.lbl_k2 = tk.Label(self.p, text="2. Kesir (Pay / Payda):", font=("Arial", 10, "bold"))
        self.lbl_k2.grid(row=2, column=0, columnspan=3, padx=12, pady=(10, 4), sticky="w")

        self.entry_pay2 = tk.Entry(self.p, width=6, font=("Arial", 11), justify="center")
        self.entry_pay2.grid(row=3, column=0, padx=(12, 4), pady=4)
        self.entry_pay2.insert(0, "3")

        self.lbl_bolu2 = tk.Label(self.p, text="/", font=("Arial", 12, "bold"))
        self.lbl_bolu2.grid(row=3, column=1, padx=2, pady=4)

        self.entry_payda2 = tk.Entry(self.p, width=6, font=("Arial", 11), justify="center")
        self.entry_payda2.grid(row=3, column=2, padx=(4, 12), pady=4)
        self.entry_payda2.insert(0, "8")

        # -------------------------------------------------------------------
        # 2. İşlem Düğmeleri (+, −, ×, ÷)
        # -------------------------------------------------------------------
        self.frame_butonlar = tk.Frame(self.p)
        self.frame_butonlar.grid(row=4, column=0, columnspan=3, pady=16)

        self.btn_topla = tk.Button(
            self.frame_butonlar,
            text="+",
            width=5,
            font=("Arial", 11, "bold"),
            command=lambda: self.hesapla("+"),
            bg="#EFF6FF",
        )
        self.btn_topla.pack(side=tk.LEFT, padx=4)

        self.btn_cikar = tk.Button(
            self.frame_butonlar,
            text="−",
            width=5,
            font=("Arial", 11, "bold"),
            command=lambda: self.hesapla("-"),
            bg="#EFF6FF",
        )
        self.btn_cikar.pack(side=tk.LEFT, padx=4)

        self.btn_carp = tk.Button(
            self.frame_butonlar,
            text="×",
            width=5,
            font=("Arial", 11, "bold"),
            command=lambda: self.hesapla("*"),
            bg="#EFF6FF",
        )
        self.btn_carp.pack(side=tk.LEFT, padx=4)

        self.btn_bol = tk.Button(
            self.frame_butonlar,
            text="÷",
            width=5,
            font=("Arial", 11, "bold"),
            command=lambda: self.hesapla("/"),
            bg="#EFF6FF",
        )
        self.btn_bol.pack(side=tk.LEFT, padx=4)

        # -------------------------------------------------------------------
        # 3. Sonuç Etiketi
        # -------------------------------------------------------------------
        self.lbl_sonuc = tk.Label(
            self.p,
            text="Sonuç: --",
            font=("Arial", 12, "bold"),
            fg="#1E3A8A",
        )
        self.lbl_sonuc.grid(row=5, column=0, columnspan=3, pady=8)

    def _kesirleri_al(self) -> tuple[KesirModeli, KesirModeli] | None:
        """Kutulardaki değerleri tamsayı olarak okuyup iki Kesir nesnesi döndürür."""
        try:
            p1 = int(self.entry_pay1.get().strip())
            pd1 = int(self.entry_payda1.get().strip())
            p2 = int(self.entry_pay2.get().strip())
            pd2 = int(self.entry_payda2.get().strip())
        except ValueError:
            messagebox.showerror("Geçersiz Girdi", "Lütfen tüm pay ve paydaları tam sayı olarak giriniz!")
            return None

        if pd1 == 0 or pd2 == 0:
            messagebox.showerror("Hata", "Payda sıfır olamaz!")
            return None

        k1 = KesirModeli(p1, pd1)
        k2 = KesirModeli(p2, pd2)
        return (k1, k2)

    def hesapla(self, islem: str) -> None:
        """Seçilen dört işlemi gerçekleştirir ve sonucu sade kesir olarak gösterir."""
        kesirler = self._kesirleri_al()
        if kesirler is None:
            return

        k1, k2 = kesirler
        try:
            if islem == "+":
                sonuc = k1 + k2
                sembol = "+"
            elif islem == "-":
                sonuc = k1 - k2
                sembol = "−"
            elif islem == "*":
                sonuc = k1 * k2
                sembol = "×"
            elif islem == "/":
                sonuc = k1 / k2
                sembol = "÷"
            else:
                return

            self.lbl_sonuc.config(text=f"{k1} {sembol} {k2} = {sonuc}")
        except ZeroDivisionError:
            messagebox.showerror("Sıfıra Bölme Hatası", "Sıfıra bölme işlemi yapılamaz!")

    def baslat(self) -> None:
        """Tkinter ana döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = KesirHesapMakinesiGUI()
    uygulama.baslat()
