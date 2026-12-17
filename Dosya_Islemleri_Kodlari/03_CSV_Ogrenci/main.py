import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem, QFileDialog, QAbstractItemView
from PyQt5.uic import loadUi
BASE = Path(__file__).resolve().parent
import csv

class Pencere(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(BASE / "main.ui"), self)
        self.bagla(self.btnEkle, self.ekle)
        self.bagla(self.btnListele, self.listele)
        self.guvenli(self.listele)

    def ekle(self):
        no, ad = self.txtNo.text().strip(), self.txtAd.text().strip()
        if not no or not ad:
            raise ValueError("Numara ve ad zorunlu.")
        with open(BASE / "ogrenciler.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([no, ad, self.spnNot.value()])
        self.listele()

    def listele(self):
        with open(BASE / "ogrenciler.csv", newline="", encoding="utf-8") as f:
            satirlar = list(csv.reader(f))
        self.goster(["Numara", "Ad Soyad", "Not"], satirlar)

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
