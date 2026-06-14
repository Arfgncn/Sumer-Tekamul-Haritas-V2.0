from __future__ import annotations


def _period_line(kind: str, cycles: list) -> str:
    if not cycles:
        return 'Dönemsel veri üretilemedi; kararı yalnızca karakter ve kapı analiziyle değerlendirin.'
    text = []
    for c in cycles[:3]:
        text.append(f"- {c.get('Başlık')}: {c.get('Dönem')} — {c.get('Yorum')}")
    return "\n".join(text)


def answer_question(question: str, gates: dict, profile: dict, cycles: list):
    q = (question or '').lower()
    if not q.strip():
        return 'Sorunuzu yazdığınızda sistem kişisel kapı, karakter refleksi, göksel dönem ve yaşam döngüsü üzerinden karar rehberi üretir.'

    if any(w in q for w in ['evlen', 'ilişki', 'aşk', 'eş', 'sevgili', 'nikah', 'boşan']):
        kind = 'İlişki / Evlilik'
    elif any(w in q for w in ['iş', 'ortak', 'para', 'yatırım', 'proje', 'sözleşme', 'imza', 'firma', 'şirket', 'unimark', 'anlaşma', 'protokol']):
        kind = 'İş / Para / Ortaklık / Sözleşme'
    elif any(w in q for w in ['taşın', 'şehir', 'ülke', 'yurt']):
        kind = 'Yer Değişimi'
    elif any(w in q for w in ['sağlık', 'hastalık', 'ameliyat']):
        kind = 'Sağlık/Kişisel Denge'
    else:
        kind = 'Genel Karar'

    ana = gates['ana']; golge = gates['golge']; destek = gates['destek']
    period = _period_line(kind, cycles)

    if kind.startswith('İş'):
        specific = (
            "Sözleşme, protokol veya ortaklık sorularında sistemin ana uyarısı şudur: sözlü güvene değil, yazılı şartlara bakın. "
            "Teslim tarihi, ödeme, sorumluluk paylaşımı, fikri mülkiyet ve çıkış şartları netleşmeden imza atmayın."
        )
        checklist = [
            'Karşı tarafın önceki davranışları ile bugünkü vaadi tutarlı mı?',
            'Sözleşmede para, süre, sorumluluk ve yetki açık mı?',
            'Sizi aceleye getiren bir baskı veya umut enerjisi var mı?',
            'Bir gün beklediğinizde aynı kararı daha sakin savunabiliyor musunuz?',
        ]
    elif kind.startswith('İlişki'):
        specific = 'İlişki kararlarında ana ölçü duygu yoğunluğu değil, davranış sürekliliği ve güven tutarlılığıdır.'
        checklist = [
            'Bu bağ sizi genişletiyor mu, daraltıyor mu?',
            'Karşı tarafın sözü ile davranışı uyumlu mu?',
            'İlişkide kendinizi korumak için rol mü yapıyorsunuz?',
            'Bu kararı yalnızlık, korku veya alışkanlık mı besliyor?',
        ]
    else:
        specific = 'Bu karar için önce niyet, sonra veri, sonra zamanlama kontrol edilmelidir.'
        checklist = [
            'Bu karar korkudan mı, bilinçli tercihten mi geliyor?',
            'Artı/eksi alanları yazılı olarak net mi?',
            'Bu kararı 48 saat sonra hâlâ aynı sakinlikle savunabilir misiniz?',
            'Destekleyen ve zorlayan işaretleri birlikte gördünüz mü?',
        ]

    checklist_md = "\n".join([f"{i}. {x}" for i, x in enumerate(checklist, start=1)])

    return f"""
### Soru Türü: {kind}

**Kişisel Kapı Tepkisi:** {ana['name']} bu soruda {ana['theme']} alanını çalıştırır. Güçlü tarafınız {ana['gift']} olabilir.

**Gölge Risk:** {golge['name']} gölgeye düştüğünde {golge['shadow']} ortaya çıkabilir. Bu nedenle kararınızı yalnızca anlık duygu, korku, baskı veya aidiyet üzerinden vermeyin.

**Destek Kapısı:** {destek['name']} size denge alanı açar. {destek['advice']}

**Karakter Refleksi:** {profile['decision']}.

**Sorunuza Özel Okuma:** {specific}

**Dönemsel Potansiyel Pencereleri:**
{period}

**Karar Öncesi Kontrol Listesi:**
{checklist_md}

**Öneri:** Bu sistem kesin hüküm vermez; size olasılıkları, kör noktaları ve dikkat alanlarını gösterir. Kararı netleştirmeden önce yazılı veriler, davranış tutarlılığı ve kendi iç baskı düzeyinizi birlikte değerlendirin.
"""
