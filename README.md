👁️ Bluesky Hidden Comment Finder (Ghost Decoder)
Bluesky üzerinde bir bildirim alıyor ama içeriği göremiyor musunuz? Bu araç, arayüzde filtrelenmiş, "hayalet" bildirim olarak kalmış veya gizlenmiş yorumları doğrudan ATProto API üzerinden çekerek gün yüzüne çıkarır.

Sosyal medya arayüzlerinin "görünmez" kıldığı verileri terminalinize getirmek için tasarlanmıştır.

🚀 Ne İşe Yarar?
Filtreleri Aşar: Algoritma tarafından spam olarak işaretlenmiş veya gizlenmiş yorumları okur.

Hayalet Bildirim Analizi: "Yorum sayısı artıyor ama içerik yok" durumlarında, silinmemiş olan tüm gizli verileri listeler.

Derin Tarama (Thread Analysis): Belirli bir gönderinin altına yazılmış tüm alt dalları (depth scanning) kontrol eder.

Engelli/Silinmiş Kontrolü: İçeriğin neden görünmediğini (silinmiş mi, engellenmiş mi) teknik raporla sunar.

🛠️ Teknik Kurulum
Gereksinimler:

Bash
pip install atproto
Kullanım:
Kodun içindeki HANDLE ve APP_PASSWORD alanlarını doldurun. Ardından analiz etmek istediğiniz gönderinin linkini yapıştırın:

Bash
python hidden_comment_finder.py
📜 Fonksiyon Özeti
Kod, gönderinin URI adresini kullanarak sunucuya doğrudan sorgu atar. Arayüzün (frontend) filtreleme katmanını baypas ederek, sunucuda (backend) mevcut olan tüm yanıt kayıtlarını hiyerarşik bir şekilde dökümler.

🛡️ Güvenlik ve Gizlilik
Bu araç sadece halka açık (public) veya izinli verilere API üzerinden ulaşır.

Kullanıcı şifrelerinizi asla kodun içinde bırakmamanız ve .env kullanmanız önerilir. ilknur berra 
