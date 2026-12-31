# PyQt5 Selamla — Git laboratuvarı

Kullanıcının adını okuyup etikete bir selamlama yazan küçük bir PyQt5 uygulaması.

## Kurulum

Bu klasörün içeriğini ders deposundan bağımsız yeni bir proje klasörüne kopyalayın. PyCharm'da o yeni klasörü açın; bir Python sanal ortamı oluşturup Terminal'de çalıştırın:

```bash
python -m pip install -r requirements.txt
python main.py
```

## 1. İlk yükleme

GitHub'da kendi hesabınızda **boş** bir repository oluşturun (README, lisans ve gitignore eklemeyin). Terminalde klasörün doğru olduğunu kontrol edin:

```bash
git --version
git init -b main
git config user.name "Ad Soyad"
git config user.email "kendi-eposta-adresiniz"
git status
git add main.py main.ui requirements.txt README.md .gitignore
git diff --staged
git commit -m "Ilk PyQt5 surumu"
git remote add origin https://github.com/KULLANICI/PROJE.git
git push -u origin main
```

KULLANICI ve PROJE alanlarını değiştirin. GitHub hesabınızın parolasını veya token'ını kaynak dosyalara eklemeyin.

## 2. Dal oluşturup yeni özellik ekleyin

```bash
git switch -c temizle-butonu
```

Qt Designer'da `btnTemizle` adlı bir QPushButton ekleyin; main.py içinde tıklandığında giriş ve sonuç alanını temizleyen metodu oluşturun. Uygulamayı test edin.

```bash
git status
git diff
git add main.py main.ui
git commit -m "Temizle butonu eklendi"
git push -u origin temizle-butonu
```

GitHub'da kendi deponuzda bu dal için Pull Request açın; değişiklikleri inceleyip birleştirin.

```bash
git switch main
git pull --ff-only origin main
git log --oneline --graph --all
```

## 3. Teslim kontrolü

- Çalışan arayüz ve boş giriş testi
- En az iki anlamlı commit
- Ayrı özellik dalı ve Pull Request
- README, requirements.txt, .gitignore
- Kendi repo bağlantınız

### Fetch first hatası alırsanız

`git remote -v` ile adresi, `git status` ile yerel değişiklikleri kontrol edin. `git fetch origin` ve `git log --oneline --graph --all` ile iki geçmişi karşılaştırın. Ortak geçmiş ve yalnızca uzak dal ilerideyse `git pull --ff-only origin main` kullanın. Ayrı geçmiş veya iki tarafta da farklı commit varsa otomatik çözüm varsaymayın; öğretim elemanına danışın. Force push yapmayın.
