# Git ve GitHub — Final için ek alıştırmalar

Bu sorular pratik amaçlıdır; gerçek sınav soruları değildir.

## Sorular

1. Git ve GitHub arasındaki temel fark nedir?
2. `git init` çalıştırmak GitHub'da otomatik depo oluşturur mu?
3. `git status` hangi üç tür bilgiyi gösterir?
4. main.py düzenleniyor, `git add main.py` çalıştırılıyor, ardından main.py yeniden düzenleniyor. `git commit` hangi değişiklikleri kaydeder?
5. `git diff` ve `git diff --staged` arasındaki fark nedir?
6. `git commit -m "Yeni özellik"` sonrasında GitHub'da değişiklikler görünmüyorsa hangi adım eksik olabilir?
7. Uzak projeyi ilk defa bilgisayarınıza almak için hangi komut kullanılır?
8. `git fetch` ile `git pull` farkı nedir?
9. `git push -u origin main` komutundaki `-u` ne işe yarar?
10. `git switch -c arayuz` ne yapar?
11. Bir dalın değişiklikleri main'e hangi komutla entegre edilebilir?
12. Git'in çakışma işaretleri görüldüğünde çözümün temel adımları nelerdir?
13. `.env` önceden Git tarafından izleniyorsa sonradan .gitignore'a eklemek yeterli midir?
14. `remote origin already exists` hatasında ilk kontrol hangi komutla yapılabilir?
15. `rejected (fetch first)` hatasının güvenli çözümünde neden doğrudan force push kullanılmamalıdır?

## Cevap anahtarı

1. Git yerel/dağıtık sürüm kontrol sistemi; GitHub uzak depo barındırma ve iş birliği platformudur.
2. Hayır; yerel Git deposu oluşturur.
3. İzlenmeyen dosyaları, stage edilmemiş değişiklikleri ve stage edilmiş değişiklikleri gösterir.
4. Son add sırasında stage edilen sürümü. Daha sonraki düzenleme için tekrar add gerekir.
5. İlki izlenen dosyalardaki stage dışı farkı, ikincisi commit'e hazırlanmış farkı gösterir.
6. Push yapılmamış veya yanlış remote/branch kullanılmış olabilir.
7. `git clone URL`.
8. Fetch uzaktaki referansları getirir; pull getirip mevcut dala entegre eder.
9. Yerel dalın uzak takip dalını ayarlar.
10. arayuz dalını oluşturur ve bu dala geçer.
11. main dalına geçip `git merge arayuz` çalıştırılabilir.
12. Çakışmalı dosyaları incele, doğru içeriği düzenle, işaretleri kaldır, test et, add ve commit yap. Rebase sürüyorsa onun tamamlanma komutunu kullan.
13. Hayır. Gerekirse `git rm --cached .env` ile izlemeyi kaldır; sızan sırları iptal et/değiştir. Eski commit'lerdeki sırlar kendiliğinden silinmez.
14. `git remote -v`. Gerekirse doğru adresle `git remote set-url origin URL`.
15. Uzak geçmişteki başkalarının commit'lerini kaybettirebilir. Önce fetch, status ve log ile geçmişi kontrol etmek, sonra uygun entegrasyonu yapmak gerekir.
