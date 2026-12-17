# Öğrenci veri aktarımı – çözüm projesi

Python 3.10+ kullanın. ZIP'i açıp PyCharm'da klasörü açın.
```bash
python -m pip install -r requirements.txt
python main.py
```
MongoDB Community Server'ın localhost:27017 üzerinde çalışıyor olması gerekir. Program MongoClient ile bağlanır. okul_db.ogrenciler ilk başarılı indeks/yazma işleminde oluşur; Compass zorunlu değildir. Compass ile mongodb://localhost:27017 adresine bağlanıp sonuçları görebilirsiniz.

## Veri kuralı
İlk sayfa, zorunlu başlıklar: Numara, Ad, Soyad, Bolum. Diğer sütunlar dikkate alınmaz. Boş veya yalnızca boşluk içeren zorunlu hücreler reddedilir, numaralar metin olarak okunur (Excel'de de metin biçiminde tutulmalıdır). QTableWidget salt okunurdur. Numara benzersizdir; ilk kayıt korunur, tekrarlar atlanır. unique indeks eski koleksiyonda zaten tekrar varsa oluşturulamaz; var olan kaydı silmeden ayrı bir sınıf veritabanı kullanın veya öğretmenle veriyi inceleyin.

## Test sırası (yeni, boş veritabanında)
1. ogrenciler.xlsx: 5 satır, 5 eklenen, 0 atlanan.
2. Aynı dosyayı tekrar kaydet: 0 eklenen, 5 atlanan.
3. mukerrer.xlsx: 1 yeni, 2 atlanan (001001 önceden mevcut).
4. eksik_sutun.xlsx, bos_hucre.xlsx, bos_dosya.xlsx: uyarı, kaydetme kapalı.
5. Dosya seçici İptal: mevcut başarılı seçim korunur.
6. MongoDB kapalı: hata gösterilir, pencere açık kalır. Yeniden başlatıp tekrar kaydedin.
7. Temizle: sadece ekran temizlenir, veritabanı silinmez.
Aktarım satır satır gerçekleşir, büyük veri için QThread ve bulk_write sonraki konular olabilir. Ağ hatası kısmi kayıt bırakabilir; tekrar çalıştırma mükerrer oluşturmaz.

## Ek görevler (öğrenciye)
- Veritabanından kayıtları listele: find({}, {"_id": 0}) ile liste oluştur, pd.DataFrame ile tabloya aktar. Önizleme ve kayıt durumunu ayrı tut.
- Bölüme göre filtre: QComboBox ile bölüm seç, collection.find({"Bolum": secilen_bolum}, {"_id": 0}).
- Excel dışa aktar: QFileDialog.getSaveFileName + df.to_excel(yol, index=False). Numara sütununu metin olarak koru.
- Hata raporu: doğrulamada sorunlu satır numaralarını ayrı bir dosyaya yaz.
