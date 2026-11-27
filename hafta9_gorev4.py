# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 27.11.2026
# Açıklama: Hafta 9 Laboratuvarı – Görev 4: Çizim Tahtası GUI

import tkinter as tk


class CizimTahtasiGUI:
    """Canvas üzerinde fare olaylarıyla serbest çizim yapılmasını sağlayan Tkinter sınıfı."""

    def __init__(self) -> None:
        """Arayüz bileşenlerini, çizim alanını ve fare olay bağlamalarını oluşturur."""
        self.p = tk.Tk()
        self.p.title("Çizim Tahtası")
        self.p.geometry("460x340")
        self.p.resizable(False, False)

        # Durum değişkenleri
        self.son_x = 0
        self.son_y = 0
        self.parca_sayisi = 0

        self.renk_var = tk.StringVar(value="black")
        self.kalinlik_var = tk.IntVar(value=2)

        # -------------------------------------------------------------------
        # 1. Üst kontrol çerçevesi (Frame)
        # -------------------------------------------------------------------
        self.frame_ust = tk.Frame(self.p, relief=tk.RAISED, bd=1)
        self.frame_ust.pack(side=tk.TOP, fill=tk.X, padx=8, pady=6)

        # Renk seçenekleri için Radiobutton bileşenleri
        self.rb_siyah = tk.Radiobutton(
            self.frame_ust,
            text="Siyah",
            variable=self.renk_var,
            value="black",
            fg="black",
        )
        self.rb_siyah.pack(side=tk.LEFT, padx=4)

        self.rb_kirmizi = tk.Radiobutton(
            self.frame_ust,
            text="Kırmızı",
            variable=self.renk_var,
            value="red",
            fg="red",
        )
        self.rb_kirmizi.pack(side=tk.LEFT, padx=4)

        self.rb_mavi = tk.Radiobutton(
            self.frame_ust,
            text="Mavi",
            variable=self.renk_var,
            value="blue",
            fg="blue",
        )
        self.rb_mavi.pack(side=tk.LEFT, padx=4)

        # Kalınlık ayarı için Scale (1–10)
        self.lbl_kalinlik = tk.Label(self.frame_ust, text="Kalınlık:", font=("Arial", 9))
        self.lbl_kalinlik.pack(side=tk.LEFT, padx=(10, 2))

        self.scale_kalinlik = tk.Scale(
            self.frame_ust,
            from_=1,
            to=10,
            orient=tk.HORIZONTAL,
            variable=self.kalinlik_var,
            length=100,
            showvalue=True,
        )
        self.scale_kalinlik.pack(side=tk.LEFT, padx=4)

        # Temizle düğmesi
        self.btn_temizle = tk.Button(
            self.frame_ust,
            text="Temizle",
            font=("Arial", 9, "bold"),
            command=self.temizle,
            bg="#FEE2E2",
        )
        self.btn_temizle.pack(side=tk.RIGHT, padx=6)

        # -------------------------------------------------------------------
        # 2. Çizim alanı (420 x 220 Canvas)
        # -------------------------------------------------------------------
        self.canvas = tk.Canvas(
            self.p,
            width=420,
            height=220,
            bg="white",
            relief=tk.SUNKEN,
            bd=2,
            cursor="crosshair",
        )
        self.canvas.pack(padx=8, pady=4)

        # Fare olaylarının bağlanması
        self.canvas.bind("<Button-1>", self.cizim_baslat)
        self.canvas.bind("<B1-Motion>", self.ciz)

        # -------------------------------------------------------------------
        # 3. Alt durum etiketi (çizilen parça sayısı)
        # -------------------------------------------------------------------
        self.lbl_durum = tk.Label(
            self.p,
            text="Çizilen parça sayısı: 0",
            font=("Arial", 10, "italic"),
            fg="#475569",
        )
        self.lbl_durum.pack(side=tk.BOTTOM, pady=6)

    def cizim_baslat(self, event: tk.Event) -> None:
        """Fare sol tuşuna basıldığında (<Button-1>) başlangıç koordinatlarını kaydeder."""
        self.son_x = event.x
        self.son_y = event.y

    def ciz(self, event: tk.Event) -> None:
        """Fare basılı sürüklenirken (<B1-Motion>) iki nokta arasında çizgi oluşturur."""
        self.canvas.create_line(
            self.son_x,
            self.son_y,
            event.x,
            event.y,
            fill=self.renk_var.get(),
            width=self.kalinlik_var.get(),
            capstyle=tk.ROUND,
            smooth=True,
        )
        self.son_x = event.x
        self.son_y = event.y
        self.parca_sayisi += 1
        self.lbl_durum.config(text=f"Çizilen parça sayısı: {self.parca_sayisi}")

    def temizle(self) -> None:
        """Tuvaldeki tüm çizimleri temizler (delete('all')) ve sayaçları sıfırlar."""
        self.canvas.delete("all")
        self.parca_sayisi = 0
        self.lbl_durum.config(text="Çizilen parça sayısı: 0")

    def baslat(self) -> None:
        """Tkinter ana döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = CizimTahtasiGUI()
    uygulama.baslat()
