import sys
from pathlib import Path
from PyQt5.uic import loadUi
from PyQt5.QtCore import QDate, Qt
from PyQt5.QtWidgets import (QApplication, QMainWindow, QMessageBox,
    QTableWidgetItem, QAbstractItemView, QInputDialog)
from pymongo.errors import PyMongoError
from requests.exceptions import RequestException
from database import Database
from weather_api import WeatherAPI

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(Path(__file__).parent / 'ui' / 'main.ui'), self)
        self.db = Database()
        self.api = WeatherAPI()
        self.hava_durumu = None
        self.hava_sehir_id = None
        self.dateGidis.setDate(QDate.currentDate())
        self.dateDonus.setDate(QDate.currentDate())
        self.tblPlanlar.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tblPlanlar.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tblPlanlar.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.btnGetir.clicked.connect(self.hava_durumu_getir)
        self.btnKaydet.clicked.connect(self.plan_kaydet)
        self.btnListele.clicked.connect(self.planlari_listele)
        self.btnGuncelle.clicked.connect(self.plan_guncelle)
        self.btnSil.clicked.connect(self.plan_sil)
        self.cmbSehir.currentIndexChanged.connect(self.hava_durumu_temizle)
        self.sehirleri_yukle()
        self.planlari_listele()

    def sehirleri_yukle(self):
        self.cmbSehir.clear()
        for sehir in self.db.sehirleri_getir():
            self.cmbSehir.addItem(sehir['name'], sehir['_id'])

    def hava_durumu_temizle(self):
        self.hava_durumu = None
        self.hava_sehir_id = None
        for label in (self.lblSicaklik,self.lblNem,self.lblRuzgar):
            label.setText('--')

    def hava_durumu_getir(self):
        self.hava_durumu_temizle()
        try:
            sehir_id = self.cmbSehir.currentData()
            sehir = self.db.sehir_getir(sehir_id)
            if sehir is None:
                QMessageBox.warning(self,'Uyarı','Şehir bulunamadı.')
                return
            hava = self.api.get_weather(sehir['latitude'],sehir['longitude'])
            self.lblSicaklik.setText(f"{hava['temperature']} °C")
            self.lblNem.setText(f"%{hava['humidity']}")
            self.lblRuzgar.setText(f"{hava['wind_speed']} km/sa")
            self.hava_durumu = hava
            self.hava_sehir_id = sehir_id
        except (RequestException, PyMongoError, KeyError, ValueError, TypeError) as hata:
            self.hava_durumu_temizle()
            QMessageBox.warning(self,'Hata',str(hata))

    def plan_kaydet(self):
        sehir_id = self.cmbSehir.currentData()
        if self.hava_durumu is None or self.hava_sehir_id != sehir_id:
            QMessageBox.warning(self,'Uyarı','Önce hava durumunu sorgulayınız.')
            return
        if self.dateDonus.date() < self.dateGidis.date():
            QMessageBox.warning(self,'Uyarı','Dönüş tarihi gidişten önce olamaz.')
            return
        plan = {'city_id':sehir_id,
                'start_date':self.dateGidis.date().toString('yyyy-MM-dd'),
                'end_date':self.dateDonus.date().toString('yyyy-MM-dd'),
                'note':self.txtNot.toPlainText(), **self.hava_durumu}
        try:
            self.db.plan_ekle(plan)
            self.txtNot.clear()
            self.planlari_listele()
            QMessageBox.information(self,'Başarılı','Plan kaydedildi.')
        except PyMongoError as hata:
            QMessageBox.warning(self,'Hata',str(hata))

    def planlari_listele(self):
        try:
            planlar = self.db.planlari_getir()
            self.tblPlanlar.clearContents()
            self.tblPlanlar.setColumnCount(7)
            self.tblPlanlar.setHorizontalHeaderLabels(['Şehir','Gidiş','Dönüş','Sıcaklık','Nem','Rüzgâr','Not'])
            self.tblPlanlar.setRowCount(len(planlar))
            for satir, plan in enumerate(planlar):
                sehir = self.db.sehir_getir(plan['city_id'])
                degerler = [sehir['name'] if sehir else 'Bilinmeyen şehir', plan['start_date'],plan['end_date'],plan['temperature'],plan['humidity'],plan['wind_speed'],plan['note']]
                for sutun, deger in enumerate(degerler):
                    item = QTableWidgetItem(str(deger))
                    if sutun == 0:
                        item.setData(Qt.UserRole, plan['_id'])
                    self.tblPlanlar.setItem(satir,sutun,item)
            self.tblPlanlar.resizeColumnsToContents()
        except PyMongoError as hata:
            QMessageBox.warning(self,'Hata',str(hata))

    def secili_plan_id(self):
        satir = self.tblPlanlar.currentRow()
        if satir < 0 or not self.tblPlanlar.selectedItems():
            QMessageBox.warning(self,'Uyarı','Bir kayıt seçiniz.')
            return None
        return self.tblPlanlar.item(satir,0).data(Qt.UserRole)

    def plan_guncelle(self):
        plan_id = self.secili_plan_id()
        if plan_id is None:
            return
        eski = self.tblPlanlar.item(self.tblPlanlar.currentRow(),6).text()
        yeni, onay = QInputDialog.getMultiLineText(self,'Plan Güncelle','Yeni not:',eski)
        if onay:
            try:
                self.db.plan_guncelle(plan_id,{'note':yeni})
                self.planlari_listele()
            except PyMongoError as hata:
                QMessageBox.warning(self,'Hata',str(hata))

    def plan_sil(self):
        plan_id = self.secili_plan_id()
        if plan_id is None:
            return
        if QMessageBox.question(self,'Silme Onayı','Seçili plan silinsin mi?',QMessageBox.Yes | QMessageBox.No,QMessageBox.No) == QMessageBox.Yes:
            try:
                self.db.plan_sil(plan_id)
                self.planlari_listele()
            except PyMongoError as hata:
                QMessageBox.warning(self,'Hata',str(hata))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    try:
        pencere = MainWindow()
        pencere.show()
    except PyMongoError as hata:
        QMessageBox.critical(None,'MongoDB Bağlantı Hatası',str(hata))
        sys.exit(1)
    sys.exit(app.exec_())
