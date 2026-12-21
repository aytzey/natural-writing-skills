# Arayüz ve CRM

Önce metni kimin göreceğini belirle. Müşteri, destek ekibi ve sistemi geliştiren kişi aynı olayla ilgili farklı bilgiye ihtiyaç duyar. Bir müşteri kaydındaki iç notu müşteriye gidecek mesaja taşıma.

## Ekranda

Ekranın başlığını, seçili filtreyi, son işlemi ve kullanılabilen düğmeleri oku. Okurun ekranda gördüğü bilgiyi tekrar etme. Ekranın görüntüsü veya açıklaması yoksa bir menü yolu, düğme, hata nedeni, zaman, otomatik yeniden deneme ya da kayıt garantisi uydurma.

Kısaltırken okurun kararını etkileyen kapsamı koru. “Borç yok” ile “Vadesi geçmiş borç yok” farklı şeyler söyler. Bir komut belli bir söz yazıldığında çalışıyorsa gerçek sözü göster. [BiP’in 2016 duyurusunda](https://medya.turkcell.com.tr/bulletins/biple-faks-gondermek-cok-kolay/) faksı onaylamak için mesaja hangi cevabın verileceği belirtilmiş. Yeni arayüzde hangi komutun çalıştığını ayrıca kontrol et.

| Bilinen durum | Ekrana uygun örnek | Korunacak ayrım |
| --- | --- | --- |
| İlk talep veya görüşme kaydı müşteriyi listede gösteriyor | Bir talep ya da görüşme kaydettiğinizde müşteriyi bu listede görürsünüz. | Müşteri ile müşteriye ait kayıt ayrı şeyler. |
| Liste başlığı “Açık faturalar”, dönem filtresi açık | Bu dönemde açık fatura yok. | Başka dönemlerdeki veya ödenmiş faturalar hakkında bir şey söylemiyoruz. |
| Bağlantı koptu, kaydın sonucu bilinmiyor | Bağlantı kesildi. Değişikliklerin kaydedilip kaydedilmediğini kontrol edemedik. | Yeniden göndermek aynı kaydı iki kez oluşturabilir. |
| Belgeyi görüntüleme yetkisi yok | Bu belgeyi görüntüleme izniniz yok. | Belge silinmiş olabilir diye tahmin yürütme. |
| İstek mutfağa gönderildi, çalışan henüz yanıtlamadı | İsteğinizi mutfağa ilettik. | Hazırlığın başladığını söylemek için erken. |
| Tarih değişikliği onaya gönderilecek | Onaya gönder | Onaylayan kişi başkası. |

**Az yer varsa** anlamı başlık, açıklama ve düğme arasında paylaştır. “Müşteri burada oluşur” gibi bir ifade görürsen kullanıcının göreceği değişikliği yaz. İlk kayda yol açan iki farklı işlem varsa kısaltırken birini kaybetme. Ayrı bir firma ve kişi ilişkisi de anlatılıyorsa o bilgiyi ilgili alanda koru.

**Mevcut ifade yeterliyse** olduğu gibi bırak. “Henüz mesaj yok.” boş bir gelen kutusunda işini görür. Hata nedeniyle yüklenemeyen bir kutuda ise yanlış bilgi verir. Aradaki farkı bağlam belirler.

**Teknik sınırları** aynen uygula. `{ad}`, `{{count}}`, `%s`, kısayol ve ürün etiketlerini değiştirme. Değişkenin son sesini bilmiyorsan eki dışarıda bırakacak bir cümle kur. Örneğin “{ad}’a gönderildi” ifadesinde adın sonuna gelecek ek değişir. “{ad} adlı kullanıcıya gönderildi” seçeneğinde ek, değişmeyen bir sözcüğe gelir. Karakter sınırını boşluk ve noktalama dahil kontrol et.

## Ekip içi notta

Satış temsilcisine bir sonraki görüşmede kullanabileceği bilgi ver. Gözlem, yorum ve soruyu ayır. Mevcut tarih, kaynak, puan, sorumlu ve sonraki adım alanlarını koru. Eksik alanları tahminle doldurma. İstenen tek satırsa aşağıdaki etiketlere gerek yok.

> **Gözlem**
>
> Otelin sitesinde beş dil seçeneği ve bir WhatsApp bağlantısı var.
>
> **Görüşmede sorulabilir**
>
> WhatsApp’tan yabancı dilde mesaj geliyor mu? Geliyorsa kim yanıtlıyor?

Sitenin beş dilde olması otele beş dilde mesaj geldiğini, ekibin zorlandığını veya satın almaya hazır olduğunu göstermez. İhtiyaç teyit edilmişse eski varsayımı tekrarlamak yerine kimin ne söylediğini kaydet.

## Müşteriye yazarken

Önce mesajdaki işi çöz. Yanıt için gereken bilgi zaten verildiyse yeniden sorma. Bir onay bekleniyorsa kimden beklendiğini, biliniyorsa nasıl haber verileceğini söyle. Konuşmayı uzatacak genel bir kapanış sorusu ekleme.

Örneğin bir otel 14.00’e kadar ücretsiz geç çıkışa yalnızca resepsiyonun müsaitlik kontrolünden sonra izin veriyor. Misafir 14.00’te çıkmak istiyor.

> Oda müsaitse 14.00’e kadar ücretsiz kalabilirsiniz. Önce resepsiyonun müsaitliği kontrol etmesi gerekiyor.

Kontrol talebini gerçekten gönderdiysen “Resepsiyona sordum” diyebilirsin. Yalnızca bu mesajı yazıyor olman işlemin yapıldığı anlamına gelmez.
