#!/usr/bin/env python3
"""Türkçe düzyazıda yinelenen yüzey kalıplarını görünür kılan sezgisel tarayıcı.

Bu araç AI dedektörü değildir ve metni otomatik olarak düzeltmez.
Yalnızca editörün yeniden okuması gereken örüntüleri raporlar.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


WORD_RE = re.compile(r"[A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]+(?:['’][A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]+)?")
SENTENCE_RE = re.compile(r"[^.!?…]+[.!?…]*", re.MULTILINE)
DEGIL_RE = re.compile(r"\bdeğil(?:di|dir|se|miş|ken|im|iz)?\b", re.IGNORECASE)
SIGNPOST_RE = re.compile(
    r"(?:^|[.!?…]\s+)(?:[\"“'‘(—-]\s*)?"
    r"(bu yüzden|bu nedenle|bununla birlikte|öte yandan|ancak|sonuç olarak|"
    r"özetle|nihayetinde|buradaki (?:fark|sorun)|asıl (?:mesele|soru|ihtiyaç))\b",
    re.IGNORECASE | re.MULTILINE,
)

PATTERNS = {
    "açık tema/sonuç işaretleri": re.compile(
        r"\b(?:bize (?:gösteriyor|hatırlatıyor)|çıkarılacak ders|hikâyenin mesajı|"
        r"nihayetinde|sonuç olarak|asıl mesele|fark etti ki)\b",
        re.IGNORECASE,
    ),
    "beden-duygu kalıpları": re.compile(
        r"\b(?:kalbi(?:nin)?|göğsü|göğsünde|boğazı|nefesi|midesi|damarlarında|"
        r"ürperdi|titredi|soğuk ter|nefesi kesildi|boğazı düğümlendi|yüreği|"
        r"avuçları terledi|çenesi kasıldı|tüyleri diken diken)\b",
        re.IGNORECASE,
    ),
    "yüksek görünürlüklü benzetme": re.compile(r"\b(?:sanki|adeta|âdeta)\b", re.IGNORECASE),
    "kurumsal geçiş dili": re.compile(
        r"\b(?:bu noktada|süreç kapsamında|önem arz etmektedir|gerçekleştirilmesi|"
        r"sağlanması hedeflenmektedir)\b",
        re.IGNORECASE,
    ),
}

EMAIL_PATTERNS = {
    "çeviri kokan e-posta açılışı": re.compile(
        r"\b(?:umarım bu e-?posta sizi iyi bulur|sizinle iletişime geçiyor olmaktan|"
        r"değerli vaktinizi ayırdığınız için)\b",
        re.IGNORECASE,
    ),
    "peşin teşekkür": re.compile(r"\b(?:şimdiden|peşinen) teşekkür(?:ler| ederim)?\b", re.IGNORECASE),
    "içeriksiz takip": re.compile(
        r"\b(?:sadece hatırlatmak istedim|öne çıkarmak istedim|dönüş yapmadınız|"
        r"gözünüzden kaçmış olabilir)\b",
        re.IGNORECASE,
    ),
}

SALES_PATTERNS = {
    "hazır satış kalıpları": re.compile(
        r"\b(?:işinizi bir üst seviyeye taşı(?:yın|mak)|potansiyelinizi ortaya çıkar(?:ın|mak)|"
        r"oyunun kurallarını değiştir(?:in|mek)|devrim niteliğinde|benzersiz çözüm|"
        r"rakiplerinizin önüne geç(?:in|mek)|hayallerinizi gerçeğe dönüştür(?:ün|mek)|"
        r"kaçırılmayacak fırsat)\b",
        re.IGNORECASE,
    ),
    "baskı ve yapay aciliyet işaretleri": re.compile(
        r"\b(?:hemen harekete geç(?:in|mek)?|son şans|son fırsat|kaçırmayın|çok geç olmadan|"
        r"yalnızca bugün|sadece bugün|stoklar tükenmeden|beklemeyin)\b",
        re.IGNORECASE,
    ),
    "kesinlik veya garanti işaretleri": re.compile(
        r"(?:%\s*100|\b(?:kesin sonuç|garantili sonuç|asla başarısız|her zaman|"
        r"piyasadaki en (?:iyi|hızlı|güvenli)|risksiz)\b)",
        re.IGNORECASE,
    ),
    "sentetik empati": re.compile(
        r"\b(?:sizi çok iyi anlıyoruz|biliyoruz ki|sizin için buradayız)\b",
        re.IGNORECASE,
    ),
}

GEZI_PATTERNS = {
    "turizm klişeleri": re.compile(
        r"\b(?:eşsiz|büyüleyici|unutulmaz|masal(?:sı| diyarı| ülkesi)|güzel atlar (?:diyarı|ülkesi)|"
        r"keşfe çık\w*|keşfedin|deneyimle\w*|tadını çıkar\w*|lezzet şöleni|ayrıcalı\w+|dolu dolu|"
        r"anılar biriktir\w*|kendinizi şımart\w*|rüya gibi|cennet|değerli misafirlerimiz)\b",
        re.IGNORECASE,
    ),
    "koşul ve teyit sözcükleri": re.compile(
        r"\b(?:teyit\w*|yazılı|isteğe bağlı|henüz|teklif\w*|dahil|hariç)\b", re.IGNORECASE
    ),
}
# StoryScope temel özelliklerinin yüzey izleri (anlatıcının temayı söylemesi, içsel kabullenişle
# çözüm, epilogla bitiş, koku imgesi). Eşikler editoryal tercih; makaleden gelmiyor.
# Desenler turkish_lower() ile küçültülmüş metinde aranır (İ/ı sorunu yüzünden).
KURMACA_PATTERNS = {
    "söylenen ders/farkındalık": re.compile(
        r"\b(?:anladı|anlamıştı|fark etti|farkına vardı|kavradı|öğrendi|öğrenmişti|"
        r"(?:yıllardır|yıllar sonra|hayatında) ilk (?:kez|defa)|"
        r"bazı şeyler(?: asla)? (?:değişmez|geri gelmez|onarılamaz)|"
        r"belki de (?:yeterliydi|mesele buydu|önemli olan buydu)|asıl önemli olan)\b"
    ),
    "epilog veya geriye bakış": re.compile(
        r"(?:^\s*(?:epilog|sonsöz)\b|\b(?:(?:yıllar|aylar|haftalar) sonra|(?:bir|iki|üç) (?:yıl|ay) sonra|"
        r"geriye (?:dönüp )?baktığında|sonraki yıllarda|(?:asla|hiç) unutmayacaktı|hep hatırlayacaktı|"
        r"daha sonra (?:anlayacaktı|fark edecekti))\b)",
        re.MULTILINE,
    ),
    "koku işareti": re.compile(
        r"\b(?:koku\w*|kokl\w*|kok(?:tu|ar|ardı|an|muş\w*|uyor\w*)|rayiha\w*|burnuna)\b"
    ),
}
# Tırnak içi konuşma ve tire/uzun çizgiyle başlayan diyalog satırları.
DIALOGUE_RE = re.compile(r"“[^”]*”|\"[^\"\n]*\"|^\s*[-—–]\s.*$", re.MULTILINE)
PROGRESSIVE_END_RE = re.compile(r"(?:yor|yoruz|yorsun|yorsunuz|yorlar)\s*[.!?…]*$")
OPTION_LIST_RE = re.compile(
    r"\b(?:ya da|veya)\b.*\w+[ae]bilir(?:sin|siniz)?\b|\b\w+[ae]bilir(?:sin|siniz)?\b.*\b(?:ya da|veya)\b",
    re.IGNORECASE,
)
REASON_RE = re.compile(r"\b(çünkü|o yüzden|bu yüzden|bu nedenle|sebebi|nedeni|gerekçesi|amaç|[a-zçğıöşü]+(?:dığı|diği|duğu|düğü|tığı|tiği|tuğu|tüğü)(?:mız|miz|muz|müz|nız|niz|nuz|nüz)? için|[a-zçğıöşü]+(?:dığından|diğinden|duğundan|düğünden|tığından|tiğinden|tuğundan|tüğünden))\b", re.IGNORECASE)

GENERIC_HEADING_RE = re.compile(
    r"^(?:giriş|sonuç|genel bakış|detaylar|daha fazlası|neden önemli|özet|kapanış)[?!.:]*$",
    re.IGNORECASE,
)
NUMBER_CLAIM_RE = re.compile(
    r"(?<!\w)(?:%\s*\d+(?:[.,]\d+)?|yüzde\s+\d+(?:[.,]\d+)?|"
    r"\d+(?:[.,]\d+)?\s*(?:%|kat|x|₺|tl|lira|iş\s+gün(?:ü|lük)?|"
    r"gün(?:lük|de|den|e|ü|ün)?|saat(?:lik|te|ten|e|i)?|"
    r"dakika(?:lık|da|dan|ya|yı)?|hafta(?:lık|da|dan|ya|yı)?|"
    r"ay(?:lık|da|dan|a|ı)?|yıl(?:lık|da|dan|a|ı)?|"
    r"müşteri(?:de|den|ye|yi)?|kullanıcı(?:da|dan|ya|yı)?|"
    r"şirket(?:te|ten|e|i)?|puan)(?=\W|$))",
    re.IGNORECASE,
)
CTA_PATTERNS = {
    "satın alma": re.compile(r"\b(?:satın al|sepete ekle|sipariş ver)\b", re.IGNORECASE),
    "deneme": re.compile(r"\b(?:denemeyi başlat|ücretsiz dene|hemen dene|kaydol)\b", re.IGNORECASE),
    "görüşme": re.compile(r"\b(?:demo iste|görüşme planla|randevu al|takvime ekle)\b", re.IGNORECASE),
    "teklif": re.compile(r"\b(?:teklif iste|teklif al|fiyat al|bize ulaş|iletişime geç)\b", re.IGNORECASE),
    "içerik": re.compile(r"\b(?:indir|örneği gör|raporu gör|karşılaştırmayı gör)\b", re.IGNORECASE),
}


def turkish_lower(text: str) -> str:
    return text.translate(str.maketrans({"I": "ı", "İ": "i"})).lower()


def read_text(source: str) -> str:
    if source == "-":
        return sys.stdin.read()
    return Path(source).read_text(encoding="utf-8-sig")


def without_code_and_link_targets(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"https?://[^\s)>]+", " ", text)


def clean_markdown_line(line: str) -> str:
    line = re.sub(r"^\s{0,3}(?:[-+*]|\d+[.)])\s+", "", line)
    line = re.sub(r"^\s{0,3}>\s?", "", line)
    return re.sub(r"[*_~`]+", "", line)


def visible_text(text: str) -> str:
    text = without_code_and_link_targets(text)
    lines = [re.sub(r"^\s{0,3}#{1,6}\s+", "", line) for line in text.splitlines()]
    return "\n".join(clean_markdown_line(line) for line in lines)


def prose_only(text: str) -> str:
    text = without_code_and_link_targets(text)
    lines = [line for line in text.splitlines() if not line.lstrip().startswith("#")]
    return "\n".join(clean_markdown_line(line) for line in lines)


def coefficient(values: list[int]) -> float | None:
    if len(values) < 2 or statistics.mean(values) == 0:
        return None
    return statistics.pstdev(values) / statistics.mean(values)


def audit(text: str, mode: str = "genel") -> dict[str, object]:
    visible = visible_text(text)
    prose = prose_only(text)
    words = WORD_RE.findall(visible)
    sentences = [part.strip() for part in SENTENCE_RE.findall(prose) if WORD_RE.search(part)]
    paragraphs = [
        part.strip()
        for part in re.split(r"\n\s*\n", prose)
        if len(WORD_RE.findall(part)) >= 3
    ]
    sentence_lengths = [len(WORD_RE.findall(sentence)) for sentence in sentences]
    paragraph_lengths = [len(WORD_RE.findall(paragraph)) for paragraph in paragraphs]

    openings: list[str] = []
    for sentence in sentences:
        found = WORD_RE.findall(turkish_lower(sentence))
        if found:
            openings.append(found[0])
    repeated_openings = {
        word: count
        for word, count in Counter(openings).most_common()
        if count >= 3
    }

    signposts = [match.group(1) for match in SIGNPOST_RE.finditer(prose)]
    pattern_counts = {name: len(pattern.findall(visible)) for name, pattern in PATTERNS.items()}
    channel_pattern_counts: dict[str, int] = {}
    numeric_claims: list[str] = []
    cta_types: list[str] = []
    cta_count = 0
    degil_count = len(DEGIL_RE.findall(visible))
    word_count = len(words)
    question_count = visible.count("?")
    exclamation_count = visible.count("!")

    headings = [
        match.group(1).strip()
        for match in re.finditer(r"^#{1,6}\s+(.+?)\s*$", text, re.MULTILINE)
    ]
    generic_headings = [heading for heading in headings if GENERIC_HEADING_RE.fullmatch(heading)]
    subject_match = re.search(r"^(?:Konu|Subject)\s*:\s*(.+?)\s*$", text, re.IGNORECASE | re.MULTILINE)
    subject = subject_match.group(1).strip() if subject_match else None
    subject_words = len(WORD_RE.findall(subject)) if subject else None
    subject_chars = len(subject) if subject else None

    first_paragraph_words = 0
    if paragraphs:
        first_paragraph_words = len(WORD_RE.findall(paragraphs[0]))

    warnings: list[str] = []
    if word_count < 500 and degil_count > 2:
        warnings.append(
            f"Kısa metinde 'değil' ailesi {degil_count} kez geçiyor; görünür X-değil-Y karşıtlıklarını elle ayır."
        )
    if word_count < 500 and len(signposts) > 2:
        warnings.append(
            f"Kısa metinde {len(signposts)} açık yön levhası var; en güçlü 1-2 tanesini bırakmayı değerlendir."
        )
    if repeated_openings:
        summary = ", ".join(f"{word}={count}" for word, count in repeated_openings.items())
        warnings.append(f"Tekrarlanan cümle başlangıçları: {summary}.")
    if pattern_counts["beden-duygu kalıpları"] > max(2, round(word_count / 250)):
        warnings.append("Bedensel duygu işaretleri yoğun; diğer duygu aktarma yollarıyla dengele.")
    if pattern_counts["açık tema/sonuç işaretleri"] > 2:
        warnings.append("Tema veya sonuç açıklama işaretleri yineleniyor; okura bırakılabilecek cümleleri ara.")

    sentence_cv = coefficient(sentence_lengths)
    paragraph_cv = coefficient(paragraph_lengths)
    if len(sentence_lengths) >= 8 and sentence_cv is not None and sentence_cv < 0.28:
        warnings.append("Cümle uzunlukları çok düzenli görünüyor; düşünce yüküne göre ritmi yeniden dinle.")
    if len(paragraph_lengths) >= 4 and paragraph_cv is not None and paragraph_cv < 0.22:
        warnings.append("Paragraf uzunlukları birbirine çok yakın; işlevlerine göre sınırları yeniden değerlendir.")

    if mode == "eposta":
        channel_pattern_counts = {
            name: len(pattern.findall(visible)) for name, pattern in EMAIL_PATTERNS.items()
        }
        if word_count > 250:
            warnings.append(
                "E-posta 250 kelimeyi aşıyor; karar için gerekli olmayan bağlamı veya ikinci bir amacı ayırmayı değerlendir."
            )
        if question_count > 3:
            warnings.append(
                f"E-postada {question_count} soru işareti var; ana talebi ve kolay yanıt yolunu belirginleştir."
            )
        if subject and (subject_words and subject_words > 9 or subject_chars and subject_chars > 60):
            warnings.append(
                f"Konu satırı {subject_words} sözcük/{subject_chars} karakter; açıklığı koruyarak kısaltılabilir mi kontrol et."
            )
        if channel_pattern_counts["çeviri kokan e-posta açılışı"]:
            warnings.append("Genel veya çeviri kokan e-posta açılışı var; gerçek bağlamla başlamayı değerlendir.")
        if channel_pattern_counts["peşin teşekkür"]:
            warnings.append("Peşin teşekkür kalıbı var; baskısız ve emeğe bağlı bir kapanış daha doğal olabilir.")
        if channel_pattern_counts["içeriksiz takip"]:
            warnings.append("Takip kalıbı tek başına değer taşımıyor olabilir; yeni bilgi veya cevap yolu ekle.")

    if mode == "blog":
        if word_count > 700 and len(headings) <= 1:
            warnings.append(
                "Uzun blogda bilgi taşıyan ara başlık görünmüyor; seçerek okuma için bölüm sınırlarını kontrol et."
            )
        if generic_headings:
            warnings.append(
                "Bağlamsız ara başlıklar: " + ", ".join(generic_headings) + ". Bölümün özgül içeriğini adlandır."
            )
        if first_paragraph_words > 140:
            warnings.append(
                f"İlk paragraf {first_paragraph_words} kelime; kısa cevap, kapsam veya bahis daha erken görünebilir."
            )

    if mode == "satis":
        channel_pattern_counts = {
            name: len(pattern.findall(visible)) for name, pattern in SALES_PATTERNS.items()
        }
        numeric_claims = NUMBER_CLAIM_RE.findall(visible)
        cta_types = [name for name, pattern in CTA_PATTERNS.items() if pattern.search(visible)]
        cta_count = sum(len(pattern.findall(visible)) for pattern in CTA_PATTERNS.values())
        if channel_pattern_counts["hazır satış kalıpları"]:
            warnings.append("Hazır satış sloganı var; teklife özgü mekanizma, kanıt veya koşulla değiştir.")
        if channel_pattern_counts["baskı ve yapay aciliyet işaretleri"]:
            warnings.append("Aciliyet/baskı dili var; gerçek son tarih veya stok kaynağını doğrula ve seçme özgürlüğünü koru.")
        if channel_pattern_counts["kesinlik veya garanti işaretleri"]:
            warnings.append("Kesinlik/garanti işareti var; iddia kapsamını kanıt ve koşullarla bire bir karşılaştır.")
        if channel_pattern_counts["sentetik empati"]:
            warnings.append("Genel empati kalıbı var; gerçek müşteri bağlamı yoksa çıkar veya somutlaştır.")
        if numeric_claims:
            warnings.append(
                f"{len(numeric_claims)} sayısal/ölçülebilir ifade bulundu; kaynak, dönem, kitle ve başlangıç düzeyini doğrula."
            )
        if len(cta_types) > 1:
            warnings.append(
                "Birden fazla CTA türü yarışıyor: " + ", ".join(cta_types) + ". Tek birincil sonraki adımı seç."
            )
        if cta_count == 0:
            warnings.append(
                "Belirgin bir CTA bulunmadı; metin okurdan eylem bekliyorsa aşamaya uygun tek sonraki adımı açıkla."
            )
        elif word_count >= 300 and cta_count == 1:
            warnings.append(
                "Uzun satış metninde CTA yalnız bir kez görünüyor; bu bir açılış sayfasıysa aynı birincil CTA ile kapanışı değerlendir."
            )
        if exclamation_count > 2:
            warnings.append(f"Satış metninde {exclamation_count} ünlem var; baskı ve yapay coşku etkisini kontrol et.")

    dialogue_share = None
    if mode == "kurmaca":
        lowered = turkish_lower(visible)
        ending = lowered[int(len(lowered) * 0.8):]
        channel_pattern_counts = {
            name: len(pattern.findall(lowered)) for name, pattern in KURMACA_PATTERNS.items()
        }
        dialogue_words = sum(
            len(WORD_RE.findall(match))
            for match in DIALOGUE_RE.findall(without_code_and_link_targets(text))
        )
        dialogue_share = round(dialogue_words / word_count, 2) if word_count else 0
        lesson = len(KURMACA_PATTERNS["söylenen ders/farkındalık"].findall(ending))
        if lesson:
            warnings.append(
                f"Son beşte birde {lesson} farkındalık/ders işareti var; anlatıcı okurun çıkarabileceğini mi "
                "söylüyor, çözüm içsel kabullenişe mi kalıyor, bak."
            )
        if KURMACA_PATTERNS["epilog veya geriye bakış"].search(ending):
            warnings.append("Son, ileriye sıçrıyor ya da geriye bakıyor; epilogu yalnız öykünün anlamını değiştiriyorsa tut.")
        smell = channel_pattern_counts["koku işareti"]
        if smell > max(2, round(word_count / 500)):
            warnings.append(f"Koku işaretleri yoğun ({smell}); yalnız sahneyi değiştirenleri bırak.")

    if mode == "gezi":
        channel_pattern_counts = {
            name: len(pattern.findall(visible)) for name, pattern in GEZI_PATTERNS.items()
        }
        if channel_pattern_counts["turizm klişeleri"]:
            warnings.append("Turizm klişesi var; yerine yalnız o yere ait somut ayrıntı koy.")
        condition = GEZI_PATTERNS["koşul ve teyit sözcükleri"]
        condition_paragraphs = sum(1 for paragraph in paragraphs if condition.search(paragraph))
        if len(paragraphs) >= 4 and condition_paragraphs / len(paragraphs) > 0.4:
            warnings.append(
                f"Koşul/teyit sözcükleri {len(paragraphs)} paragrafın {condition_paragraphs} tanesine dağılmış; anlatıda bir kez, fiyat bloğunda tam yaz."
            )
        progressive = sum(1 for sentence in sentences if PROGRESSIVE_END_RE.search(turkish_lower(sentence)))
        if len(sentences) >= 10 and progressive / len(sentences) >= 0.8:
            warnings.append(
                f"{len(sentences)} cümlenin {progressive} tanesi -yor kipiyle bitiyor; gerekçe, karşıtlık veya ayrıntıyla ritmi kır."
            )
        option_sentences = [sentence for sentence in sentences if OPTION_LIST_RE.search(sentence)]
        if len(option_sentences) >= 2:
            warnings.append(
                f"{len(option_sentences)} cümle okura seçenek sayıyor (ya da + -ebilirsin); ortamı anlat, kararı okura bırak."
            )
        if word_count >= 200 and not REASON_RE.search(visible):
            warnings.append("Hiçbir program kararının gerekçesi yok (çünkü, o yüzden, sebebi...); en az iki seçimi gerekçelendir.")

    return {
        "mode": mode,
        "words": word_count,
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "mean_sentence_words": round(statistics.mean(sentence_lengths), 1) if sentence_lengths else 0,
        "sentence_length_cv": round(sentence_cv, 2) if sentence_cv is not None else None,
        "paragraph_length_cv": round(paragraph_cv, 2) if paragraph_cv is not None else None,
        "degil_family_count": degil_count,
        "signpost_openings": signposts,
        "pattern_counts": pattern_counts,
        "channel_pattern_counts": channel_pattern_counts,
        "numeric_claims": numeric_claims,
        "cta_types": cta_types,
        "cta_count": cta_count,
        "headings": headings,
        "generic_headings": generic_headings,
        "subject": subject,
        "subject_words": subject_words,
        "subject_chars": subject_chars,
        "question_marks": question_count,
        "exclamation_marks": exclamation_count,
        "repeated_sentence_openings": repeated_openings,
        "dialogue_share": dialogue_share,
        "warnings": warnings,
    }


def print_text(result: dict[str, object]) -> None:
    print(
        f"mod: {result['mode']} | {result['words']} kelime | {result['sentences']} cümle | "
        f"{result['paragraphs']} paragraf | ort. {result['mean_sentence_words']} kelime/cümle"
    )
    print(f"'değil' ailesi: {result['degil_family_count']}")
    signposts = result["signpost_openings"]
    print("Yön levhaları: " + (", ".join(signposts) if signposts else "yok"))
    for name, count in result["pattern_counts"].items():
        print(f"{name}: {count}")
    for name, count in result["channel_pattern_counts"].items():
        print(f"{name}: {count}")
    if result["subject"]:
        print(
            f"Konu satırı: {result['subject_words']} sözcük / {result['subject_chars']} karakter"
        )
    if result["dialogue_share"] is not None:
        print(f"diyalog payı (konuşma içindeki kelimeler): {result['dialogue_share']}")
    warnings = result["warnings"]
    if warnings:
        print("\nEditör uyarıları:")
        for warning in warnings:
            print(f"- {warning}")
    else:
        print("\nBelirgin mekanik tekrar uyarısı yok. Yine de anlam ve ses denetimi gerekir.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="UTF-8 metin dosyası; stdin için -")
    parser.add_argument(
        "--mode",
        choices=("genel", "eposta", "blog", "satis", "kurmaca", "gezi"),
        default="genel",
        help="Mecraya özgü ek uyarıları etkinleştir",
    )
    parser.add_argument("--json", action="store_true", help="Sonucu JSON yaz")
    parser.add_argument("--selftest", action="store_true", help="gezi modunun örnek metinlerde çalıştığını doğrula")
    args = parser.parse_args()
    if args.selftest:
        cliche = "Siz değerli misafirlerimizle eşsiz Kapadokya'ya doğru yola çıkıyoruz. Matta uzanabilir ya da oturabilirsiniz. Dilerseniz dinlenebilir veya gezebilirsiniz."
        clean = "Sabah dokuzda çıkıyoruz; güneş 17.20'de battığı için vadiye 16.15'te varıyoruz. Yol uzun, açık konuşalım."
        warned = audit(cliche, "gezi")["warnings"]
        assert any("klişe" in w for w in warned) and any("seçenek" in w for w in warned), warned
        assert not any("klişe" in w or "seçenek" in w for w in audit(clean, "gezi")["warnings"])
        body = " ".join(["Mara sandığı tekneye taşıdı ve ağları iki kez saydı."] * 20)
        lesson = body + "\n\nİşte o an, yasın gidecek yeri olmayan bir sevgi olduğunu anladı."
        epilog = body + "\n\n## Epilog\n\nYıllar sonra liman sessizdi."
        smelly = "Katran kokusu. Tuz kokuyordu. Balık kokan ağlar. Burnuna ip kokusu geldi. " * 3
        dialog = "— Neredeydin?\n\nKapıyı kapattı. “Dışarıdaydım,” dedi."

        def has(sample: str, mode: str, needle: str) -> bool:
            return any(needle in w for w in audit(sample, mode)["warnings"])

        assert has(lesson, "kurmaca", "farkındalık/ders") and not has(body, "kurmaca", "farkındalık/ders")
        assert not has(lesson, "eposta", "farkındalık/ders")
        assert has(epilog, "kurmaca", "geriye bakıyor") and not has(body, "kurmaca", "geriye bakıyor")
        assert has(smelly, "kurmaca", "Koku işaretleri yoğun")
        assert audit("Yüreği burkuldu, avuçları terledi.", "kurmaca")["pattern_counts"]["beden-duygu kalıpları"] == 2
        assert 0.2 < audit(dialog, "kurmaca")["dialogue_share"] < 0.6
        assert audit(body, "eposta")["dialogue_share"] is None
        print("selftest ok")
        return 0
    result = audit(read_text(args.source), mode=args.mode)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_text(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
