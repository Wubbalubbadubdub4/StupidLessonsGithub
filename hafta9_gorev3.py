# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 3: Vigenère Arayüzü GUI

import tkinter as tk
from tkinter import messagebox
from vigenere_modeli import vigenere


class VigenereGUI:
    """Vigenère şifreleme ve çözme işlemlerini sağlayan Tkinter arayüz sınıfı."""

    def __init__(self) -> None:
        """Pencere bileşenlerini, giriş kutularını, düğmeleri ve Enter bağlamasını oluşturur."""
        self.p = tk.Tk()
        self.p.title("Vigenère Şifreleyici")
        self.p.geometry("420x240")
        self.p.resizable(False, False)

        # Değişkenler
        self.metin_var = tk.StringVar(value="Attack at dawn")
        self.anahtar_var = tk.StringVar(value="LEMON")

        # Metin girişi
        self.lbl_metin = tk.Label(self.p, text="Metin:", font=("Arial", 10))
        self.lbl_metin.grid(row=0, column=0, padx=14, pady=10, sticky="w")

        self.entry_metin = tk.Entry(
            self.p, textvariable=self.metin_var, font=("Arial", 10), width=28
        )
        self.entry_metin.grid(row=0, column=1, padx=14, pady=10, sticky="ew")

        # Anahtar girişi
        self.lbl_anahtar = tk.Label(self.p, text="Anahtar:", font=("Arial", 10))
        self.lbl_anahtar.grid(row=1, column=0, padx=14, pady=10, sticky="w")

        self.entry_anahtar = tk.Entry(
            self.p, textvariable=self.anahtar_var, font=("Arial", 10), width=28
        )
        self.entry_anahtar.grid(row=1, column=1, padx=14, pady=10, sticky="ew")

        # Düğmeler
        self.btn_sifrele = tk.Button(
            self.p,
            text="Şifrele",
            font=("Arial", 10, "bold"),
            width=12,
            bg="#DBEAFE",
            command=self.sifrele,
        )
        self.btn_sifrele.grid(row=2, column=0, padx=14, pady=12)

        self.btn_coz = tk.Button(
            self.p,
            text="Çöz",
            font=("Arial", 10, "bold"),
            width=12,
            bg="#FEE2E2",
            command=self.coz,
        )
        self.btn_coz.grid(row=2, column=1, padx=14, pady=12, sticky="w")

        # Sonuç etiketi
        self.lbl_sonuc = tk.Label(
            self.p,
            text="Sonuç: --",
            font=("Arial", 11, "bold"),
            fg="#1E3A8A",
            wraplength=380,
        )
        self.lbl_sonuc.grid(row=3, column=0, columnspan=2, padx=14, pady=14)

        # Enter tuşu (<Return>) da Şifrele gibi çalışsın
        self.p.bind("<Return>", lambda event: self.sifrele())

    def _anahtar_dogrula(self) -> str | None:
        """Anahtarı denetler; boşsa veya yalnızca harflerden oluşmuyorsa hata mesajı gösterir."""
        anahtar = self.anahtar_var.get().strip()
        if not anahtar or not anahtar.isalpha():
            messagebox.showerror(
                "Geçersiz Anahtar",
                "Anahtar boş olamaz ve yalnızca harflerden oluşmalıdır!",
            )
            return None
        return anahtar

    def sifrele(self) -> None:
        """Metni verilen anahtarla şifreler (yon=1) ve sonucu etikete yazar."""
        anahtar = self._anahtar_dogrula()
        if anahtar is not None:
            metin = self.metin_var.get()
            sonuc = vigenere(metin, anahtar, yon=1)
            self.lbl_sonuc.config(text=f"Sonuç: {sonuc}")

    def coz(self) -> None:
        """Metni verilen anahtarla çözer (yon=-1) ve sonucu etikete yazar."""
        anahtar = self._anahtar_dogrula()
        if anahtar is not None:
            metin = self.metin_var.get()
            sonuc = vigenere(metin, anahtar, yon=-1)
            self.lbl_sonuc.config(text=f"Sonuç: {sonuc}")

    def baslat(self) -> None:
        """Tkinter ana döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = VigenereGUI()
    uygulama.baslat()
