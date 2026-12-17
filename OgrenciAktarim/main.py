import sys
from pathlib import Path

import pandas as pd
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QFileDialog, QTableWidgetItem,
    QMessageBox, QHeaderView
)
from PyQt5.uic import loadUi
from pymongo import MongoClient
from pymongo.errors import PyMongoError, DuplicateKeyError

BASE = Path(__file__).resolve().parent
SUTUNLAR = ["Numara", "Ad", "Soyad", "Bolum"]

def excel_oku(yol):
    """İlk çalışma sayfasını oku ve kayıt şemasını doğrula."""
    # keep_default_na=False: "NA" gibi gerçek metinleri boş kabul etme.
    df = pd.read_excel(yol, dtype=str, keep_default_na=False)
    eksik = [s for s in SUTUNLAR if s not in df.columns]
    if eksik:
        raise ValueError("Eksik sütun: " + ", ".join(eksik))
    # Sadece hedef şemayı al; gereksiz Excel sütunlarını dışarıda bırak.
    df = df[SUTUNLAR].copy()
    if df.empty:
        raise ValueError("Excel dosyasında öğrenci kaydı yok.")
    for sutun in SUTUNLAR:
        df[sutun] = df[sutun].str.strip()
    bos = df.eq("").any(axis=1)
    if bos.any():
        satirlar = ", ".join(str(i + 2) for i in df.index[bos][:10])
        raise ValueError("Boş zorunlu hücre bulunan Excel satırı: " + satirlar)
    return df

def kayitlari_ekle(collection, kayitlar):
    """Mevcut kayıtları değiştirme; yeni numaraları ekle."""
    # MongoDB, ilk başarılı indeks/yazma işleminde DB ve koleksiyonu oluşturur.
    collection.create_index("Numara", unique=True)
    eklenen = atlanan = 0
    for kayit in kayitlar:
        try:
            sonuc = collection.update_one(
                {"Numara": kayit["Numara"]},
                {"$setOnInsert": kayit},
                upsert=True
            )
            if sonuc.upserted_id is not None:
                eklenen += 1
            else:
                atlanan += 1
        except DuplicateKeyError:
            # Eşzamanlı aktarımda diğer istemci aynı numarayı eklemiş olabilir.
            if collection.find_one({"Numara": kayit["Numara"]}, {"_id": 1}):
                atlanan += 1
            else:
                raise
    return eklenen, atlanan

class Pencere(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(BASE / "main.ui"), self)
        self.df = None
        self.client = MongoClient("mongodb://localhost:27017/",
                                  serverSelectionTimeoutMS=3000)
        self.collection = self.client["okul_db"]["ogrenciler"]
        self.btnSec.clicked.connect(self.dosya_sec)
        self.btnKaydet.clicked.connect(self.kaydet)
        self.btnTemizle.clicked.connect(self.temizle)
        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

    def dosya_sec(self):
        yol, _ = QFileDialog.getOpenFileName(
            self, "Excel Dosyası Seç", str(BASE), "Excel (*.xlsx)"
        )
        if not yol:
            return  # İptal: önceki başarılı seçim korunur.
        self.temizle()  # Yeni dosya hatalıysa eski veri yanlışlıkla kaydedilmesin.
        try:
            self.df = excel_oku(yol)
            self.tabloya_aktar()
        except Exception as hata:
            self.temizle()
            QMessageBox.warning(self, "Excel hatası", str(hata))
            return
        self.txtDosya.setText(yol)
        self.lblDurum.setText(f"{len(self.df)} kayıt yüklendi.")
        self.btnKaydet.setEnabled(True)

    def tabloya_aktar(self):
        satir, sutun = self.df.shape
        self.tablo.setRowCount(satir)
        self.tablo.setColumnCount(sutun)
        self.tablo.setHorizontalHeaderLabels(self.df.columns.tolist())
        for i in range(satir):
            for j in range(sutun):
                veri = str(self.df.iloc[i, j])
                self.tablo.setItem(i, j, QTableWidgetItem(veri))

    def kaydet(self):
        if self.df is None or self.df.empty:
            QMessageBox.warning(self, "Uyarı", "Önce Excel dosyası seçiniz.")
            return
        try:
            self.client.admin.command("ping")  # Gerçek bağlantıyı doğrula.
            kayitlar = self.df.to_dict("records")
            eklenen, atlanan = kayitlari_ekle(self.collection, kayitlar)
        except PyMongoError as hata:
            self.lblDurum.setText("Kayıt işlemi tamamlanamadı.")
            QMessageBox.critical(
                self, "MongoDB hatası",
                "Sunucunun açık olduğunu ve koleksiyon indeksini kontrol edin. "
                "Bazı satırlar eklenmiş olabilir; tekrar denemek güvenlidir.\n" + str(hata)
            )
            return
        mesaj = f"Eklenen: {eklenen} | Mükerrer/atlanan: {atlanan}"
        self.lblDurum.setText(mesaj)
        QMessageBox.information(self, "Aktarım sonucu", mesaj)

    def temizle(self):
        self.df = None
        self.tablo.setRowCount(0)
        self.tablo.setColumnCount(0)
        self.txtDosya.clear()
        self.lblDurum.setText("Dosya seçilmedi")
        self.btnKaydet.setEnabled(False)

    def closeEvent(self, event):
        self.client.close()
        super().closeEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = Pencere()
    pencere.show()
    sys.exit(app.exec_())
