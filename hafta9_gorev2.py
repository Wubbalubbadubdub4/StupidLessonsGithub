# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 2: VKİ Hesaplayıcı GUI

import tkinter as tk
from tkinter import messagebox
from vki_modeli import VkiModeli


class VkiGUI:
    """Vücut Kitle İndeksi hesaplama ve sağlık durumunu renkli gösteren Tkinter sınıfı."""

    def __init__(self) -> None:
        """Pencereyi, girdi değişkenlerini (DoubleVar, IntVar) ve bileşenleri oluşturur."""
        self.p = tk.Tk()
        self.p.title("VKİ Hesaplayıcı")
        self.p.geometry("380x300")
        self.p.resizable(False, False)

        # Tkinter değişkenleri
        self.kilo_var = tk.DoubleVar(value=70.0)
        self.boy_var = tk.IntVar(value=175)

        # Kilo alanı
        self.lbl_kilo = tk.Label(self.p, text="Kilo (kg):", font=("Arial", 10))
        self.lbl_kilo.grid(row=0, column=0, padx=16, pady=12, sticky="w")

        self.entry_kilo = tk.Entry(self.p, textvariable=self.kilo_var, font=("Arial", 10), width=14)
        self.entry_kilo.grid(row=0, column=1, padx=16, pady=12, sticky="ew")

        # Boy ölçeği (Scale 140–210 cm)
        self.lbl_boy = tk.Label(self.p, text="Boy (cm):", font=("Arial", 10))
        self.lbl_boy.grid(row=1, column=0, padx=16, pady=12, sticky="w")

        self.scale_boy = tk.Scale(
            self.p,
            from_=140,
            to=210,
            orient=tk.HORIZONTAL,
            variable=self.boy_var,
            font=("Arial", 9),
            length=180,
        )
        self.scale_boy.grid(row=1, column=1, padx=16, pady=12)

        # Hesapla düğmesi
        self.btn_hesapla = tk.Button(
            self.p,
            text="Hesapla",
            font=("Arial", 10, "bold"),
            bg="#E2E8F0",
            width=14,
            command=self.hesapla,
        )
        self.btn_hesapla.grid(row=2, column=0, columnspan=2, pady=14)

        # Sonuç etiketi
        self.lbl_sonuc = tk.Label(
            self.p,
            text="VKİ: -- · Durum: --",
            font=("Arial", 12, "bold"),
            fg="#334155",
        )
        self.lbl_sonuc.grid(row=3, column=0, columnspan=2, padx=16, pady=12)

    def hesapla(self) -> None:
        """Kullanıcının girdiği kilo ve boy değerlerini alarak VKİ ve durum rengini günceller."""
        try:
            kilo = float(self.kilo_var.get())
            boy = float(self.boy_var.get())
            if kilo <= 0 or boy <= 0:
                raise ValueError
        except (ValueError, tk.TclError):
            messagebox.showerror("Hata", "Lütfen geçerli pozitif bir kilo değeri giriniz!")
            return

        model = VkiModeli(kilo, boy)
        vki_degeri = model.vki_hesapla()
        durum, renk = model.durum_ve_renk()

        # Sonucun yazdırılması ve yazı renginin ayarlanması: config(fg=...)
        self.lbl_sonuc.config(
            text=f"VKİ: {vki_degeri:.2f} · {durum}",
            fg=renk,
        )

    def baslat(self) -> None:
        """Tkinter ana döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = VkiGUI()
    uygulama.baslat()
