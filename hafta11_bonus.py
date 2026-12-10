# Ad Soyad: Alp Dinçoğlu
# Öğrenci Numarası: 20253006040
# Tarih: 11.12.2026
# Açıklama: Hafta 11 Laboratuvarı – Bonus Görev: 3×3 Tkinter XOX Oyunu

import tkinter as tk
from tkinter import messagebox


def tahta_olustur(boyut: int = 3) -> list[list[str]]:
    """Boşluk karakterlerinden oluşan boyut×boyut XOX tahtası oluşturur."""
    return [[" "] * boyut for _ in range(boyut)]


def kazanan(t: list[list[str]]) -> str | None:
    """Dersteki 8 hat kontrolüyle (satırlar, sütunlar, iki köşegen) kazananı döndürür (okuyan)."""
    n = len(t)
    hatlar = [satir for satir in t]
    hatlar += [[t[r][c] for r in range(n)] for c in range(n)]
    hatlar += [[t[i][i] for i in range(n)], [t[i][n - 1 - i] for i in range(n)]]

    for h in hatlar:
        if h[0] != " " and h.count(h[0]) == n:
            return h[0]
    return None


def berabere_mi(t: list[list[str]]) -> bool:
    """Kazanan yoksa ve boş hücre kalmadıysa True döndürür (okuyan)."""
    if kazanan(t) is not None:
        return False
    for satir in t:
        if " " in satir:
            return False
    return True


class XoxGUI:
    """İki boyutlu liste tabanlı 3×3 XOX oyunu Tkinter arayüz sınıfı."""

    def __init__(self) -> None:
        """Pencereyi, oyun tahtasını, 3×3 düğme ızgarasını ve durum etiketini oluşturur."""
        self.p = tk.Tk()
        self.p.title("XOX Oyunu")
        self.p.resizable(False, False)

        self.boyut = 3
        self.tahta = tahta_olustur(self.boyut)
        self.sira = "X"
        self.oyun_bitti = False

        # Üst durum etiketi
        self.lbl_durum = tk.Label(self.p, text="Sıra: X", font=("Arial", 13, "bold"))
        self.lbl_durum.pack(pady=(10, 6))

        # 3x3 düğme çerçevesi (ebeveyn içinde yalnızca grid kullanılır)
        self.frame_tahta = tk.Frame(self.p, padx=10, pady=6)
        self.frame_tahta.pack()

        self.dugmeler: list[list[tk.Button | None]] = [
            [None] * self.boyut for _ in range(self.boyut)
        ]

        for i in range(self.boyut):
            for j in range(self.boyut):
                btn = tk.Button(
                    self.frame_tahta,
                    text=" ",
                    font=("Arial", 20, "bold"),
                    width=4,
                    height=2,
                    command=lambda r=i, c=j: self.hamle_yap(r, c),
                )
                btn.grid(row=i, column=j, padx=3, pady=3)
                self.dugmeler[i][j] = btn

        # Alt sıfırlama düğmesi
        self.btn_yeni = tk.Button(
            self.p,
            text="Yeni Oyun",
            font=("Arial", 10, "bold"),
            command=self.yeni_oyun,
        )
        self.btn_yeni.pack(pady=(6, 12))

    def hamle_yap(self, i: int, j: int) -> None:
        """Seçilen hücre boşsa sıradaki oyuncunun işaretini koyar ve oyun sonucunu denetler."""
        if self.oyun_bitti or self.tahta[i][j] != " ":
            return

        self.tahta[i][j] = self.sira
        btn = self.dugmeler[i][j]
        if btn is not None:
            renk = "#1D4ED8" if self.sira == "X" else "#DC2626"
            btn.config(text=self.sira, fg=renk)

        galip = kazanan(self.tahta)
        if galip is not None:
            self.oyun_bitti = True
            self.lbl_durum.config(text=f"Kazanan: {galip}")
            messagebox.showinfo("Oyun Bitti", f"Kazanan: {galip}!")
            return

        if berabere_mi(self.tahta):
            self.oyun_bitti = True
            self.lbl_durum.config(text="Beraberlik!")
            messagebox.showinfo("Oyun Bitti", "Oyun berabere bitti!")
            return

        self.sira = "O" if self.sira == "X" else "X"
        self.lbl_durum.config(text=f"Sıra: {self.sira}")

    def yeni_oyun(self) -> None:
        """Tahtayı, sırayı ve tüm düğmeleri başlangıç durumuna döndürür."""
        self.tahta = tahta_olustur(self.boyut)
        self.sira = "X"
        self.oyun_bitti = False
        self.lbl_durum.config(text="Sıra: X")

        for i in range(self.boyut):
            for j in range(self.boyut):
                btn = self.dugmeler[i][j]
                if btn is not None:
                    btn.config(text=" ", fg="black")

    def baslat(self) -> None:
        """Tkinter ana olay döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    oyun = XoxGUI()
    oyun.baslat()
