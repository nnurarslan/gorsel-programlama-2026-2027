import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem, QFileDialog, QAbstractItemView
from PyQt5.uic import loadUi
BASE = Path(__file__).resolve().parent
import pandas as pd

class Pencere(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(BASE / "main.ui"), self)
        self.df = None
        self.bagla(self.btnHesapla, self.hesapla)
        self.bagla(self.btnAktar, self.aktar)

    def hesapla(self):
        df = pd.read_excel(BASE / "notlar.xlsx")
        for sutun in ["Vize", "Final"]:
            df[sutun] = pd.to_numeric(df[sutun], errors="raise")
            if not df[sutun].between(0, 100).all():
                raise ValueError("Notlar 0-100 arasında ve eksiksiz olmalı.")
        df["Ortalama"] = df["Vize"] * 0.4 + df["Final"] * 0.6
        df["Durum"] = df["Ortalama"].apply(lambda x: "Geçti" if x >= 60 else "Kaldı")
        self.df = df
        self.goster(df.columns.tolist(), df.values.tolist())
        self.lblOrtalama.setText(f"Sınıf ortalaması: {df['Ortalama'].mean():.2f}")

    def aktar(self):
        if self.df is None:
            raise ValueError("Önce hesaplayın.")
        self.df.to_excel(BASE / "sonuclar.xlsx", index=False)
        QMessageBox.information(self, "Bilgi", "sonuclar.xlsx kaydedildi.")

    def bagla(self, buton, metot):
        buton.clicked.connect(lambda: self.guvenli(metot))

    def guvenli(self, metot):
        try:
            metot()
        except Exception as hata:
            QMessageBox.warning(self, "Hata", str(hata))

    def goster(self, basliklar, satirlar):
        self.tablo.setColumnCount(len(basliklar))
        self.tablo.setHorizontalHeaderLabels(basliklar)
        self.tablo.setRowCount(len(satirlar))
        for i, satir in enumerate(satirlar):
            for j, deger in enumerate(satir):
                self.tablo.setItem(i, j, QTableWidgetItem(str(deger)))
        self.tablo.resizeColumnsToContents()
        self.tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = Pencere()
    pencere.show()
    sys.exit(app.exec_())
