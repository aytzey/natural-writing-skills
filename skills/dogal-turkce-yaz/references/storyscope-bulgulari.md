# StoryScope bulguları ve aktarım sınırları

## Kaynak

Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer ve John Wieting, *StoryScope: Investigating Idiosyncrasies in AI Fiction*, COLM 2026, arXiv:2604.03136v6 (10 Ağustos 2026). Kod, istemler, model öyküleri ve özellik değerleri: https://github.com/jenna-russell/storyscope.

Bu dosya makalenin bulgularını yazarken sorulacak sorulara çevirir. AI dedektörü, kalite puanı ya da insan yazarlığının kanıtı değildir. Makale İngilizce öyküleri inceler; bulguların Türkçeye geçip geçmediği sınanmamıştır.

## Çalışma neyi ölçtü

- Books3'ten 10.272 yayımlanmış İngilizce kısa öykü alındı. Her biri için bir LLM öyküden geriye doğru bir yazma istemi çıkardı ve beş model aynı istemden yazdı: Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2 ve Kimi K2.5. Toplam 61.608 öykü var, ortalama uzunluk 4.753 kelime.
- Her öykü önce on anlatı boyutunda yapılandırılmış bir taslağa indirildi: karakterler, sosyal ağ, olaylar, olay örgüsü, yapı, mekân, zaman, açığa çıkma, bakış açısı ve üslup. Bir LLM bu taslakları kaynaklar arasında karşılaştırıp kapalı uçlu 304 özellik önerdi. Ardından Gemini 3 Flash her öyküyü her özellikte puanladı.
- İnsan/AI ayrımında macro-F1 değerleri şöyle: üslup çıkarılmış anlatı özellikleri 93,2; anlatı ve üslup birlikte 96,0; yalnız üslup 85,8; 30 temel özellik tek başına 84,8. Altı kaynaktan hangisinin yazdığını bulmada anlatı özellikleri 68,4'e, üslupla birlikte 77,3'e ulaşıyor.
- Ham metinle eğitilen sınıflandırıcılar (ModernBERT, biçemsel özellikler, TF-IDF) insan ve AI öykülerini hâlâ 99,7–99,9 düzeyinde ayırıyor. Yapısal düzeltme metni saptanamaz kılmaz, böyle bir söz verme.
- Sinyal boyutlara yayılmış durumda. Hiçbir boyut tek başına yetmiyor (en iyisi olan karakterler 80,2'de kalıyor), hiçbiri de vazgeçilmez değil (herhangi biri çıkarılınca kayıp en çok 1,2 puan).
- Uzunluğu eşitlenmiş alt kümede sonuç değişmiyor (eşitlemeden önce de sonra da 93,2). Altı tür arasında anlamlı bir fark yok: en zoru polisiye (90,0), en kolayı tarihî kurmaca (96,2). Ezberlenmiş olabilecek öyküler çıkarıldığında da sonuç aynı.
- Yüzeyi düzeltmek yapıya dokunmuyor. 278 Gemini öyküsünde klişeler, gereksiz açıklamalar ve mor nesir yeniden yazıldığında anlatı temelli tespit yalnızca 95,5'ten 93,9'a düştü.

## 30 temel özellik

"1–5" yazan satırlar ölçek ortalamasıdır, "sıra." yazanlar sıralı kodların ortalamasıdır. Geri kalanlar, o seçeneğin görüldüğü öykülerin oranını verir. Her fark beş modelin hepsinde geçerlidir.

### Model öyküleri anlamı fazla açıklıyor

| Özellik | İnsan | AI | Yazarken sorulacak soru |
|---|---:|---:|---|
| Tematik açıklık ve ders verme (1–5) | 3,28 | 3,94 | Öykü anlamı yaşatıyor mu, açıklıyor mu? |
| Ahlaki ya da felsefi ağırlık (1–5) | 3,26 | 3,68 | Ahlaki soru, olayların taşıyabileceğinden yüksek sesle mi soruluyor? |
| Tematik birlik (1–5) | 4,41 | 4,74 | Her yan hat ve her süs aynı temayı mı gösteriyor? |
| Anlatıcının temayı yorumlaması | %52 | %77 | Anlatıcı, çoğu zaman sonda, dersi kendisi söylüyor mu? |
| Felsefi tartışmaya dönen diyalog | %34 | %59 | Karakterler birbirinden bir şey istemek yerine temayı mı tartışıyor? |
| Belirsiz yankı olarak kalan göndermeler | %50 | %72 | Gönderme bir eseri adıyla anmak yerine "eski bir hikâye"yi mi işaret ediyor? |

### Model öyküleri duyguyu beden, duyu ve mekânla sahneliyor

| Özellik | İnsan | AI | Yazarken sorulacak soru |
|---|---:|---:|---|
| Duygunun esas olarak bedenle verilmesi | %38 | %81 | Korku her seferinde daralan göğüs ve soğuk ter mi? |
| Baskın duyular arasında koku | %57 | %82 | Koku sahnede bir şeyi değiştiriyor mu? |
| Mekânın iç dünyayı yansıtması (1–5) | 3,58 | 4,07 | Hava ve ışık kendiliğinden ruh hâline mi uyuyor? |
| Doğa ve ekoloji vurgusu (1–5) | 2,83 | 3,21 | Doğa öykü için mi orada, yoksa fon olarak mı? |
| Duyusal yoğunluk (1–5) | 3,66 | 3,93 | Her sahne duyusal ayrıntıyla mı dolu? |
| İç dünyaya inme derinliği (1–5) | 3,67 | 3,93 | Anlatım her düşünceyi mi aktarıyor? |

### Model öyküleri yapıyı sadeleştiriyor

| Özellik | İnsan | AI | Yazarken sorulacak soru |
|---|---:|---:|---|
| Tek ve kesintisiz neden-sonuç zinciri (1–5) | 3,92 | 4,20 | Her olay bir sonrakini mi doğuruyor, zincirin dışından hiçbir şey girmiyor mu? |
| Çözümün kahramanın seçimine dayanması | %46 | %69 | Dış koşula, ortak sorumluluğa ya da kayba yer var mı? |
| İçsel kavrayış ya da kabullenişle çözüm | %27 | %47 | Bir farkındalık, olayın yerine mi geçmiş? |
| Alt olay örgüsünün hiç olmaması | %57 | %79 | Bu uzunlukta ikinci bir baskı hattı ilkini derinleştirir mi? |
| Ana karakterin dış görünüşüyle tanıtılması | %30 | %52 | Konuşarak ya da bir şey yaparak girebilir mi? |
| Açılışın okuru fiziksel bir mekâna yerleştirmesi (sıra.) | 2,12 | 2,33 | Öykü baskıyla değil odayla mı açılıyor? |
| Mekânın ince ayrıntısı (sıra.) | 2,27 | 2,53 | Oda, sahnenin gerektirdiğinden titiz mi çiziliyor? |
| Büyük tehlikeden önce karaktere bağ kurma (1–5) | 2,76 | 2,99 | Bir şey tehlikeye girmeden önceki hazırlık uzun mu? |

### İnsan öyküleri sayfanın dışına uzanıyor, zamanı büküyor, daha çok çeşitleniyor

| Özellik | İnsan | AI | İhtiyatlı kullanım |
|---|---:|---:|---|
| Gerçek bir esere ya da yazara adıyla gönderme | %47 | %24 | Yalnız doğal ve doğrulanabilir olduğunda adını an. |
| Açık ve örtük göndermenin dengesi | %37 | %16 | Göndermeye süs değil anlam yükle. |
| Dördüncü duvarın geçirgenliği (sıra.) | 0,67 | 0,39 | Yalnız anlatıcının okuru bilmesi için bir nedeni varsa. |
| Okura doğrudan hitap (sıra.) | 0,28 | 0,07 | İki tarafta da seyrek; asla varsayılan değil. |
| Sürprizin önceki sahneleri yeniden okutması (1–5) | 3,28 | 2,95 | Açığa çıkacak şeyin yeniden anlamlandıracağı ayrıntıyı önceden yerleştir. |
| Kronolojik kesintililik (1–5) | 2,40 | 2,12 | Fark küçük: insan öykülerinin çoğu da kronolojik. |
| Bir bilgiyi geciktirmek için zaman sıçraması (1–5) | 1,96 | 1,68 | Yalnız gecikme okurun anladığını değiştiriyorsa. |
| Geri ya da ileri dönüş yoğunluğu (1–5) | 2,58 | 2,31 | Yalnız geçmiş, şimdiki sahnenin anlamını değiştiriyorsa. |
| Mekân çeşitliliği (sıra.) | 1,34 | 1,08 | Öykü ilerledikçe yer de değişsin. |
| Diyaloğun metindeki payı (1–5) | 2,95 | 2,70 | Çatışan insanlar varsa sahneyi konuşmada oynat. |
| Temaya paralel alt olay örgüsü | %42 | %21 | Yalnız uzunluk ve ana gerilim taşıyorsa ekle. |
| Ahlaken ikircikli kahraman | %59 | %38 | İkircikliği gerçek bir çıkar çatışmasına dayandır. |
| Duygunun doğrudan adlandırılması | %29 | %8 | Düz bir "korkuyordu" serbest; "anlatma, göster" mutlak kural değil. |

Sayıları okurken:

- Makalenin metni dördüncü duvar ve okura hitap sonuçlarını "%67'ye %39" ve "%28'e %7" diye verir, oysa Tablo 16 ikisini de sıralı ortalama olarak gösterir. Bunları yüzde diye aktarma.
- Zamanla ilgili özelliklerde fark 1–5 ölçeğinde yaklaşık 0,3 puan. Geri dönüş seçeneklerden biri, çare değil; Gemini de sık geri dönüş kullanıyor.
- Makalede iki örnek var. İnsan yazarın polisiyesi cenazede açılıp onlarca yıl geriye sarabilir; model aynı öyküyü ilk ipucundan büyük açıklamaya kadar sırayla anlatır. İnsan "korkuyordu" yazar; model daralan göğsü, soğuk teri ve sönen lambayı verir.

## İnsan öykülerinde yoğunlaşan özellikler

Temel kümenin dışında insan öykülerine en özgü olanlar şunlar: ana karakteri diyalog içinde tanıtmak, tek bir odak karakter, açığa çıkacak şeyleri sona doğru saklamak ve tür sınırlarını aşmaya çalışan bir iddia.

## Model parmak izleri: kendi ailene bak

Her modelin kendine özgü alışkanlıkları da var. Bu ailelerden birine aitsen kendi satırını taslağına yöneltilmiş sorular olarak oku. Çalışma 2025 sonu ile 2026 başının belirli sürümlerini sınadı; yeni sürümler farklı davranabilir. Hiçbir satırı sabit bir onarım reçetesine çevirme.

| Aile (sınanan sürüm) | Öne çıkan alışkanlıklar |
|---|---|
| Claude (Sonnet 4.6) | Altı kaynak içinde en düz olay yükselişi; en tekdüze anlatı sesi; epilogla ya da ileriye sıçrayarak biten öyküler; "çığ gibi" değil sessiz bitişler; rüya ya da görü sahnesi yok; tür geleneklerini bükmek yerine sürdürme (%62'ye karşı %39–56); tekinsiz ya da perili mekân havası. |
| GPT (GPT-5.4) | Olayı dedikodu ya da söylentinin yürütmesi (%64'e karşı %44–55); yıllar, hatta onlarca yıl sonrasından geriye bakan anlatıcı; beklentiyi öteki modellerden sık bozma (%41'e karşı %27–36); az alışkanlık anlatımı ("her sabah kapıyı açardı" türü); kısmi ya da belirsiz barışmalar; kalabalık kadro. |
| Gemini (3 Flash) | En derli toplu bitişler ve uzun kapanışlar; kasvetli, bunaltıcı mekânlar (%88); sosyal çevresi genişleyen kahraman; kuşatma ya da çile kurgusu; çoğunlukla doğrudan konuşma; karakteri dış görünüşüyle tanıtma; sık geri dönüş. |
| DeepSeek (V3.2) | Kritik bağlamı başa yığma; duyguyu davranışla verme; geçmişi öykünün her yerine eşit serpiştirme. |
| Kimi (K2.5) | Az belirgin alışkanlık; karakteri bir eylemin içinde tanıtma; olayın ortasından açılış; model öbeğinin en sıradan merkezi. |

Claude için sorular: Baskı sahneden sahneye gerçekten artıyor mu? Öykü epilogdan önce bitse daha sert inmez mi? Herhangi bir seçim türün beklentisini büküyor mu, yoksa her adım okurun beklediği yere mi düşüyor?

GPT için sorular: Söylenti bir iş görüyor mu, yoksa varsayılan motor mu? Geriye bakan çerçeve, daha yakından anlatımın veremeyeceği bir şey katıyor mu?

## Nadirlik hedef değil

Makale nadirliği, bir öykünün özellik uzayında kendisine en çok benzeyen öykülere olan uzaklığıyla ölçüyor. Ortalama nadirlik yüzdeliği insan öykülerinde 0,71, model öykülerinde 0,49 (Cohen d 0,83). Aynı istemin altı sürümü içinde en nadir olan, %57,8 oranında insan öyküsü. Yine de dağılımlar büyük ölçüde örtüşüyor: test öykülerinin en nadir %1'inde 42 insan, 41 model öyküsü var. Yazarlar nadirliği özgünlüğün yerine geçen bir ölçüt olarak seçti; kaliteyi ölçmüyor. Özgünlüğü rastgele olayla, gereksiz zaman kırılmasıyla ya da tuhaf sözcükle taklit etme.

## Tablolar kadar yöntemi de al

1. **Düzyazıyı değil taslağı denetle.** Öyküyü bitirince makaledeki alanlarla kendine özel bir taslak çıkar:
   - karakterler: her biri için rol, duygu çizgisi ve motivasyon çizgisi;
   - ilişkiler;
   - olayların sırası ve aralarındaki neden-sonuç bağları;
   - olay örgüsü: temalar, özet, ders, ana çatışma ve öykünün kavisi;
   - mekânlar;
   - zaman: yapı, geri dönüşler, sıçramalar;
   - açığa çıkma: neyin saklandığı, hangi sürprizlerin olduğu ve ne zaman geldikleri;
   - bakış açısı ve sahnelerin kimin gözünden görüldüğü.

   Yazarlar ham öyküleri karşılaştırdığında bulduğu farklar çoğunlukla üslupla ilgiliydi. Taslakları karşılaştırdığında ise farklar yapısaldı; iki yöntemin ilk 20 özelliğinden yalnız 6'sı örtüştü. Düzyazıyı okumak dikkati sözcüklere çekiyor.
2. **Her seferinde tek boyuta bak.** Bütün özellikleri tek geçişte puanlamak üçte birini yanıtsız bıraktı, en çok da açığa çıkma ve zamanı. Her geçişte tek boyuta bakınca kapsama %95'e çıktı. Açığa çıkma ve zaman, denetimin sonunda unutulup gitmesin.
3. **Ders alanını sına.** Taslaktaki `ders` alanını anlatıcının ya da bir karakterin cümlesinden aynen alıntı yaparak doldurabiliyorsan öykü dersini açıkça söylüyor demektir. O alan ya boş kalsın ya da okur onu kendisi doldurabilsin.
4. **İstemdeki temayı metin değil niyet say.** Çalışmadaki istemler öykünün kavisini adıyla söylüyordu ("forever altering her perspective on the living and the dead"). İstem temayı söylüyorsa onu kendine yön olarak sakla, anlatıya aktarma. Bu bir çıkarım, sınanmış bir sonuç değil.
5. **Önce yapıyı, en son yüzeyi değiştir.** Klişe ve mor nesir düzeltmeleri yapısal profili neredeyse hiç kıpırdatmadı. Taslak sıradan okunuyorsa sözcüklere dokunmadan önce karakterin hareket alanını, neden-sonuç zincirini, zamanı, açığa çıkmayı ya da bitişi değiştir.

## Aktarım ilkesi

1. Önce tür sözleşmesini ve niyeti belirle.
2. Bu metne uymayan baskın varsayılanlardan en çok 2-3 tanesini adlandır.
3. Yapıyı sözcüklerden önce değiştir.
4. Her değişiklik sahneye, sava ya da sese bir işlev kazandırsın.
5. Tabloları tersine çevirip insan tarafındaki her özelliği aynı öyküye doldurma; bu yalnızca yeni bir kalıp üretir.

## Kurmaca dışı metin ve Türkçe: yalnızca hipotez

Çalışma yalnız uzun İngilizce kurmacayı sınadı. Üç örüntü kişisel deneme, konuşma ve anlatısal kurgu dışı metinlere de geçebilir; orada soru olarak denetlemeye değer: dersi söyleyen bir bitiş, kaynağını hiç adlandırmayan bir gönderme ve gerçekte birkaç nedeni olan olayları tek, derli toplu bir neden-sonuç çizgisine dizmek. Türkçe metinde de aynı örüntülere bak, ama oranları Türkçe için ölçüt sanma. StoryScope'u kurmaca dışı ya da Türkçe yazı hakkında kanıt diye gösterme.

## Geçerlilik sınırları

- Veri tek kaynaktan (Books3) gelen İngilizce, uzun ve yayımlanmış kurmacadır. İnsan öyküleri editörden geçmiş olabilir; model öyküleri tek seferde üretilmiştir.
- İstemleri bir LLM insan öykülerinden geriye doğru çıkardı ve istemler tema, özet ve üslup yönlendirmesi içeriyor. Gemini, DeepSeek ve Kimi istenen uzunluğun yarısı kadar yazdı (hedef ortalama 6.000 kelimeye yakınken 3.000 kelime civarı); hedefe en çok Claude yaklaştı.
- Özellikleri LLM'ler buldu ve puanladı. İnsan doğrulaması 12 öykü ve 240 maddede iki işaretleyiciyle yapıldı: insan–model uyumu κ 0,84, insan–insan uyumu κ 0,74.
- "Üslupsuz", üslupla ilgili 47 özelliğin çıkarıldığı anlamına geliyor; puanlayan model yine tam metni okudu.
- Parmak izleri beş belirli model sürümünü anlatıyor; sürüm değişince geçerliliğini yitirebilir.
- Tür analizi yalnız yeterli örneği olan altı kategoriyi kapsıyor.

StoryScope'u yapısal tekdüzeliği fark ettiren bir mercek olarak kullan. Ne kural kitabı ne de dedektör.
