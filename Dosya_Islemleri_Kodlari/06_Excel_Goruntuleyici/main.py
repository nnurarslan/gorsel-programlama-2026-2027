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
        self.bagla(self.btnAc, self.ac)
        self.bagla(self.btnKaydet, self.kaydet)

    def ac(self):
        yol, _ = QFileDialog.getOpenFileName(self, "Excel Aç", str(BASE), "Excel (*.xlsx)")
        if not yol:
            return
        self.df = pd.read_excel(yol)
        df = self.df.fillna("")
        self.goster(df.columns.astype(str).tolist(), df.values.tolist())
        self.lblDurum.setText(f"{len(df)} satır, {len(df.columns)} sütun")

    def kaydet(self):
        if self.df is None:
            raise ValueError("Önce Excel açın.")
        yol, _ = QFileDialog.getSaveFileName(self, "Kaydet", str(BASE / "sonuc.xlsx"), "Excel (*.xlsx)")
        if yol:
            if not yol.lower().endswith(".xlsx"):
                yol += ".xlsx"
            self.df.to_excel(yol, index=False)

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
