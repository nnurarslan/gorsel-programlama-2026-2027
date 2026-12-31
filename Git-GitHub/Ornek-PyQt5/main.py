import sys
from pathlib import Path
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(Path(__file__).with_name("main.ui")), self)
        self.btnGoster.clicked.connect(self.selamla)

    def selamla(self):
        ad = self.txtAd.text().strip()
        self.lblSonuc.setText(f"Merhaba, {ad}!" if ad else "Lütfen adınızı giriniz.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
