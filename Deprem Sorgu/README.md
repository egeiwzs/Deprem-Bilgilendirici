# 🌍 Canlı Deprem Takip & Bildirim Sistemi

Bu proje, AFAD ve Kandilli Rasathanesi verilerini anlık olarak takip eden, web arayüzü üzerinden son depremleri listeleyen ve yeni bir deprem olduğunda tarayıcı üzerinden **sesli ve görsel bildirim** gönderen basit bir web uygulamasıdır.

## 🚀 Özellikler

* **Anlık Veri:** Deprem verileri API üzerinden 30 saniyede bir otomatik güncellenir.
* **Web Bildirimleri:** Tarayıcı açık olduğu sürece, yeni bir deprem algılandığında anlık bildirim gönderir.
* **Sesli Uyarı:** Yeni deprem kayıtlarında kullanıcıyı uyarmak için ses çalar.
* **Log Tutma:** Son deprem verileri kullanıcı arayüzünde kronolojik olarak listelenir.
* **Mobil Uyumlu:** Sade ve duyarlı (responsive) tasarım.

## 🛠 Kurulum

1.  **Python Yükleyin:** Bilgisayarınızda Python'un yüklü olduğundan emin olun.
2.  **Kütüphaneleri Kurun:**
    ```bash
    pip install flask requests
    ```
3.  **Projeyi Çalıştırın:**
    ```bash
    python app.py
    ```
4.  **Erişim:** Tarayıcınızdan `http://127.0.0.1:5000` adresine gidin.

## 📂 Dosya Yapısı

* `app.py`: Flask backend sunucusu ve API veri çekme işlemleri.
* `templates/index.html`: Web arayüzü, JavaScript bildirim yönetimi ve tasarım.
* `README.md`: Proje dökümantasyonu.

## ⚠️ Önemli Not
Bu uygulama verileri kamuya açık API'lerden alır. Deprem verilerinin sisteme düşmesi, deprem anından 1-5 dakika sonra gerçekleşebilir. Bu bir "erken uyarı sistemi" değil, bir **"anlık bilgilendirme monitörü"**dür.

## 📝 Gelecek Planları
- [ ] Depremleri şiddetine göre filtreleme.
- [ ] Harita üzerinde deprem konumlarını gösterme.
- [ ] Önemli depremleri bir `.txt` veya `.csv` dosyasına loglama.