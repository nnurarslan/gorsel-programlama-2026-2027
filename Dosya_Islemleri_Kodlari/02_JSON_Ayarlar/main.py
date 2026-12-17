import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem, QFileDialog, QAbstractItemView
from PyQt5.uic import loadUi
BASE = Path(__file__).resolve().parent
import json

class Pencere(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(BASE / "main.ui"), self)
        self.bagla(self.btnKaydet, self.kaydet)
        self.bagla(self.btnYukle, self.yukle)

    def kaydet(self):
        ayar = {"ad": self.txtAd.text(), "tema": self.cmbTema.currentText(),
                "boyut": self.spnBoyut.value(), "bildirim": self.chkBildirim.isChecked()}
        with open(BASE / "ayarlar.json", "w", encoding="utf-8") as f:
            json.dump(ayar, f, indent=4, ensure_ascii=False)

    def yukle(self):
        with open(BASE / "ayarlar.json", encoding="utf-8") as f:
            ayar = json.load(f)
        self.txtAd.setText(ayar["ad"])
        self.cmbTema.setCurrentText(ayar["tema"])
        self.spnBoyut.setValue(ayar["boyut"])
        self.chkBildirim.setChecked(ayar["bildirim"])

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
