import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem, QFileDialog, QAbstractItemView
from PyQt5.uic import loadUi
BASE = Path(__file__).resolve().parent


class Pencere(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(BASE / "main.ui"), self)
        self.bagla(self.btnKaydet, self.kaydet)
        self.bagla(self.btnOku, self.oku)
        self.btnTemizle.clicked.connect(self.txtGunluk.clear)

    def kaydet(self):
        metin = self.txtGunluk.toPlainText().strip()
        if not metin:
            raise ValueError("Metin boş olamaz.")
        with open(BASE / "gunluk.txt", "a", encoding="utf-8") as f:
            f.write(metin + "\n")
        self.txtGunluk.clear()

    def oku(self):
        with open(BASE / "gunluk.txt", encoding="utf-8") as f:
            self.txtGunluk.setPlainText(f.read())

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
