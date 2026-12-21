# Doğal Türkçe Yaz · Write Natural English

E-postanızı kısaltırken hitabınızı koruyun, blog yazınızdaki tekrarları ayıklayın veya İngilizce bir metni çeviri kokan kalıplardan arındırın. İki beceri de yazarken verdiğiniz bilgileri ve kendi üslubunuzu korumaya odaklanır.

## Bağlantıyla kurulum

Aşağıdaki mesajı kopyalayıp kullandığınız asistana gönderin.

```text
https://github.com/aytzey/natural-writing-skills
Bu depodaki Türkçe ve İngilizce yazma becerilerini incele ve ikisini de benim için kur. Aynı adlı bir beceri varsa üzerine yazma. Kurulumu doğrula. Hesabıma doğrudan kuramıyorsan iki ZIP bağlantısını ve kullandığım uygulamada nereye yükleyeceğimi göster.
```

## ChatGPT ve Claude

| Beceri | İndir | İçeriği incele |
| --- | --- | --- |
| Doğal Türkçe Yaz | [Türkçe ZIP](https://github.com/aytzey/natural-writing-skills/releases/latest/download/dogal-turkce-yaz.zip) | [Türkçe rehberler ve betik](skills/dogal-turkce-yaz) |
| Write Natural English | [English ZIP](https://github.com/aytzey/natural-writing-skills/releases/latest/download/write-natural-english.zip) | [English guides and scripts](skills/write-natural-english) |

ZIP bağlantıları son yayımlanan pakete gider. Türkçe rehberin en güncel hâli için [ana daldaki klasörü](skills/dogal-turkce-yaz) kullanın. Paket gerekiyorsa `skills/` içinden yalnızca `dogal-turkce-yaz` klasörünü ZIP olarak sıkıştırın.

İstediğiniz dili indirin. İkisini de kullanacaksanız ZIP dosyalarını açmadan ayrı ayrı yükleyin. GitHub’ın **Code → Download ZIP** seçeneği tüm depoyu indirir.

- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** içinde **Skills → Add → Upload from your computer** yolunu izleyin. Tarama tamamlanınca becerinin kurulu olduğunu kontrol edin.
- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** içinde [Plugins](https://claude.ai/plugins) → **Add → Upload plugin** yolunu izleyin. Kenar çubuğunda **Customize** görüyorsanız **Customize → Skills → + → Create skill → Upload a skill** seçeneğini kullanın.

Hesabınızda yükleme seçeneği yoksa ZIP’i açıp klasördeki `SKILL.md` ve ilgili `references` dosyalarını sohbete ekleyin. “Bu sohbet boyunca eklediğim yazım rehberlerini uygula” diyebilirsiniz. Bu yöntem yalnızca o sohbet için geçerlidir.

## Codex ve Claude Code

Terminalde Node.js ve Git varsa şu komut iki beceriyi de her iki uygulamaya kurar. Aynı adlı yerel değişiklikleriniz varsa önce yedekleyin.

```sh
npx skills add aytzey/natural-writing-skills -g -a codex claude-code -y
```

Tek uygulama için komutta yalnızca `-a codex` veya `-a claude-code` bırakın. Elle kurmak isterseniz `skills/` altındaki iki klasörü içerikleriyle birlikte [Codex](https://developers.openai.com/codex/skills/) için `~/.agents/skills/`, [Claude Code](https://code.claude.com/docs/en/skills) için `~/.claude/skills/` altına kopyalayın.

Yeni bir oturum açın. Codex’te `$dogal-turkce-yaz` veya `$write-natural-english`, Claude Code’da `/dogal-turkce-yaz` veya `/write-natural-english` yazarak beceriyi çağırın.

## İlk deneme

> Doğal Türkçe Yaz ile şu mesajı kısalt. “Siz” hitabını koru. “Yarın gerçekleştirmeyi planladığımız toplantının saat 14.00 yerine 15.00’te yapılmasının sizin için uygun olup olmadığını öğrenmek isterim.”

> Use Write Natural English to make this email sound warmer. Keep the deadline. “I am writing to kindly request that you provide your feedback on the draft by Friday.”

## Türkçe sayfa, arayüz ve sunum örnekleri

- [Açılış sayfası](skills/dogal-turkce-yaz/references/acilis-sayfasi.md) için 12 Türkçe örneği inceleyin. İlk ekranı yazarken düğmenin nereye gittiğini de söyleyin.
- [Arayüz ve CRM](skills/dogal-turkce-yaz/references/arayuz-ve-crm.md) için kullanıcının gördüğü ekranı ve işlemin hangi aşamada olduğunu belirtin.
- [Sunum](skills/dogal-turkce-yaz/references/sunum.md) için başlıkları, dinleyiciyi ve varsa konuşma notlarını verin.

> Doğal Türkçe Yaz ile şu bildirimi düzelt. “İade işleminiz başarıyla gerçekleştirildi.” Yalnızca talebi aldık, iadeyi henüz onaylamadık. Tek cümle ver.

Her iki beceri de uzun metinlerde tekrarları ve kalıplaşmış ifadeleri görmek için Python 3 varsa yerel bir betik kullanır. Python yoksa aynı kontrolleri metni okuyarak yapar.

Türkçe tarayıcıda `--mode landing --parca` tek başlığı veya kartı, `--mode arayuz` ve `--mode crm` kısa metinleri inceler. `--mode sunum` başlıkları Markdown, “Slayt 1 — …” veya yalnızca numaralı başlıklardan oluşan bir liste olarak okur. Uyarılar editöre hangi satıra bakacağını söyler.

Depo kökünde `python3 -m unittest discover -s tests -v` komutuyla otomatik testleri çalıştırabilirsiniz. Yazının sesini ve anlamını değerlendirmek için [karşılaştırmalı yazım denemelerini](tests/turkce-yazim-denemeleri.md) kullanın.
