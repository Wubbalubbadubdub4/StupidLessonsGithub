# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 5: Hedefi Vur Oyunu GUI

import tkinter as tk
from tkinter import messagebox
from oyun_modeli import OyunModeli


class HedefiVurGUI:
    """Hedefi Vur oyununu Canvas ve after() zamanlayıcısıyla sunan Tkinter arayüz sınıfı."""

    def __init__(self) -> None:
        """Pencere bileşenlerini, puan/süre etiketlerini ve Canvas çizim alanını oluşturur."""
        self.p = tk.Tk()
        self.p.title("Hedefi Vur Oyunu")
        self.p.geometry("450x380")
        self.p.resizable(False, False)

        self.canvas_w = 420
        self.canvas_h = 280

        # Model örneği (Tkinter içermez)
        self.model = OyunModeli(yaricap=22, toplam_sure=30)
        self.model.hedefi_tasi(self.canvas_w, self.canvas_h)

        # -------------------------------------------------------------------
        # 1. Bilgi paneli (Puan ve Kalan Süre)
        # -------------------------------------------------------------------
        self.frame_bilgi = tk.Frame(self.p, relief=tk.GROOVE, bd=1)
        self.frame_bilgi.pack(side=tk.TOP, fill=tk.X, padx=12, pady=8)

        self.lbl_puan = tk.Label(
            self.frame_bilgi,
            text=f"Puan: {self.model.puan}",
            font=("Arial", 11, "bold"),
            fg="#15803D",
        )
        self.lbl_puan.pack(side=tk.LEFT, padx=12, pady=6)

        self.lbl_sure = tk.Label(
            self.frame_bilgi,
            text=f"Kalan Süre: {self.model.kalan_sure} sn",
            font=("Arial", 11, "bold"),
            fg="#B91C1C",
        )
        self.lbl_sure.pack(side=tk.RIGHT, padx=12, pady=6)

        # -------------------------------------------------------------------
        # 2. Oyun tuvali (Canvas)
        # -------------------------------------------------------------------
        self.canvas = tk.Canvas(
            self.p,
            width=self.canvas_w,
            height=self.canvas_h,
            bg="#F1F5F9",
            relief=tk.SUNKEN,
            bd=2,
            cursor="tcross",
        )
        self.canvas.pack(padx=12, pady=6)

        # Tıklama olayı
        self.canvas.bind("<Button-1>", self.tiklama_kontrolu)

        # Hedefi başlangıçta çizme
        self.hedefi_ciz()

        # after(1000, ...) ile 1 saniyelik zamanlayıcıyı başlatma
        self.zamanlayici_id = self.p.after(1000, self.zamanlayici_adimi)

    def hedefi_ciz(self) -> None:
        """Hedef dairesini ve merkez noktasını Canvas üzerinde çizer."""
        self.canvas.delete("hedef")
        x = self.model.hedef_x
        y = self.model.hedef_y
        r = self.model.yaricap

        # Dış halka
        self.canvas.create_oval(
            x - r,
            y - r,
            x + r,
            y + r,
            fill="#EF4444",
            outline="#991B1B",
            width=2,
            tags="hedef",
        )
        # İç halka
        r_ic = r * 0.55
        self.canvas.create_oval(
            x - r_ic,
            y - r_ic,
            x + r_ic,
            y + r_ic,
            fill="#FFFFFF",
            outline="#991B1B",
            width=1,
            tags="hedef",
        )
        # Merkez nokta
        r_merkez = r * 0.22
        self.canvas.create_oval(
            x - r_merkez,
            y - r_merkez,
            x + r_merkez,
            y + r_merkez,
            fill="#DC2626",
            outline="",
            tags="hedef",
        )

    def tiklama_kontrolu(self, event: tk.Event) -> None:
        """Tıklanan koordinatın hedefe isabet edip etmediğini kontrol eder."""
        if self.model.oyun_bitti:
            return

        if self.model.isabet_mi(event.x, event.y):
            self.model.isabet_kaydet(self.canvas_w, self.canvas_h)
            self.lbl_puan.config(text=f"Puan: {self.model.puan}")
            self.hedefi_ciz()

    def zamanlayici_adimi(self) -> None:
        """Her 1 saniyede bir kalan süreyi azaltır, hedefi taşır ve süre bitimini kontrol eder."""
        devam_ediyor = self.model.saniye_ilerlet(self.canvas_w, self.canvas_h)
        self.lbl_sure.config(text=f"Kalan Süre: {self.model.kalan_sure} sn")

        if devam_ediyor:
            self.hedefi_ciz()
            # Bir sonraki saniye için zamanlayıcıyı kur
            self.zamanlayici_id = self.p.after(1000, self.zamanlayici_adimi)
        else:
            # Süre doldu, oyunu durdur ve puanı göster
            self.canvas.delete("hedef")
            messagebox.showinfo(
                "Oyun Bitti",
                f"Süre doldu!\nToplam Puanınız: {self.model.puan}",
            )

    def baslat(self) -> None:
        """Tkinter ana döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = HedefiVurGUI()
    uygulama.baslat()
