# Sunum ve konuşmacı notları

Önce sunumun nasıl kullanılacağını öğrenmek için verilen bağlama bak. Sahnedeki dinleyici ekrana kısa süre bakar. Sonradan tek başına okunacak dosyada sonuç, kapsam ve önemli koşul slaytta kalmalı. Yalnızca başlıklar isteniyorsa not yazma.

## Başlıkları gövdeden ayrı oku

Başlıkları sırayla yan yana getir. Birbirini izleyen slaytlarda örnek mi ilerliyor, deneyin sonucu mu değişiyor, ekip bir karar mı verecek? Başlık o değişikliği taşısın. Dinleyicinin cevabını beklediğin bir yerde soru çok işe yarayabilir. Her slayt aynı soruyu başka kelimelerle soruyorsa örneği, sonucu veya verilmesi gereken kararı öne çıkar.

Bir teknik gösterimin olası başlıkları şöyle olabilir.

1. Ajan hangi testi çalıştırmak istedi?
2. İzin vermeyince test hiç başlamadı
3. İkinci denemede üç testten biri başarısız oldu
4. Aynı hatayı kendi makinemizde de görebiliyor muyuz?

Burada ilk ve son sorunun işi farklı. Ortadaki iki başlık denemelerin sonucunu veriyor. Bir soru-cevap turunda, sınavda veya aynı deneyi farklı araçlarla karşılaştırırken benzer başlıklar okura yardımcı olabilir. Sayıya bakıp soruları gelişigüzel değiştirme.

## Slayt ve konuşma

“İzin kontrolünün olumsuz sonucu da gözlemdir” gibi bir cümleyi aktörlerine ayır. Bir ajan test çalıştırmak istedi. Yetkili izin vermedi. Test hiç başlamadı. Ekrana ne yazacağın bu slaytın görevine bağlı.

**Slayt**

> **Testi çalıştırmaya izin verilmedi**
>
> Ajanın aldığı yanıt izinle ilgili. Test sonucu yok.

**Konuşmacı notu**

> Ajan testi başlatmak istedi, ben izin vermedim. Şimdi kayıtta “test başarısız” yazsaydı siz nerede hata arardınız? Kodda. Oysa henüz kodu sınamadık.

Bu temsili gösterimde kararı konuşmacı verdi. Gerçekte otomatik bir politika engellediyse “ben” deme. İzin denetimi, aracın döndürdüğü yanıt ve testin sonucu farklı bilgilerdir. Konuşmacı notu ekrandaki yazıyı başka sözcüklerle okumak yerine dinleyicinin yanılabileceği yeri açıklayabilir.

## Teknik ayrıntı

- Ekip “harness”, “commit” veya “API” diyorsa sırf Türkçeleştirmek için yeni bir terim üretme. Terim yabancıysa örnek üzerinde işini göster. Tek bir izin örneğinden yola çıkıp aracın bütün görevlerini o örneğe indirgeme.
- “Tek temiz koşu” gibi kısa bir söz gördüğünde neyin ölçüldüğüne bak. Bir test bir kez geçtiyse “Test bir kez geçti” yeter. Ortam sıfırlandıysa ve bu önemliyse ayrıca söyle. Bir çalıştırmadan güvenilirlik oranı çıkarma.
- Karar verilmediyse iki seçeneğin neyi değiştirdiğini göster. Örneğin “43. satır hatalı. İlk 42 satırı kaydedelim mi, dosyanın tamamını mı geri çevirelim?” Tartışma bitmeden tercih açıklama.
- Sonuç slaytında deney koşulunu, karşılaştırılan sürümleri, birimi, tarihi, örneklem büyüklüğünü ve kaynağı gerektiği yerde tut. İlişki gördüğün yerde nedensellik ilan etme. Komutları, dosya adlarını ve gerçek hata çıktılarını düz yazı gibi düzeltme.

Son okumada notları sesli söyle. Konuşmacı cümleyi tamamlamak için başa dönüyorsa böl. Ekrandaki bir soruyu notlar da soruyorsa bunlardan birinin yerini cevap veya örnek alabilir. Süre, slayt numaraları ve korunması istenen başlıklar değişmesin.
