from __future__ import annotations
from PIL import Image, ImageOps, ImageFilter
import numpy as np


def _level(value: float, low: float, high: float) -> str:
    if value >= high:
        return 'Yüksek'
    if value >= low:
        return 'Orta'
    return 'Düşük'


def analyze_palm_image(uploaded_file, gates: dict | None = None, profile: dict | None = None):
    """Avuç içi görselinden sembolik karakter yorumu üretir.

    Bu modül tıbbi teşhis, kesin kader veya kesin olay tarihi üretmez. Görsel kalitesine göre
    çizgi belirginliği, kontrast ve iz yoğunluğu gibi destekleyici göstergeler çıkarır; sonra
    Sümer Kapıları ve karakter motoruyla çapraz yorumlanabilecek metinler üretir.
    """
    if uploaded_file is None:
        return {
            'status': 'empty',
            'summary': 'Avuç içi görseli yüklenmedi. Bu bölüm fotoğraf yüklendiğinde detaylı sembolik analiz üretir.',
            'details': [],
            'blind_spot_count': 0,
            'blind_spots_from_palm': [],
        }

    img = Image.open(uploaded_file).convert('L')
    img = ImageOps.exif_transpose(img).resize((520, 520))
    auto = ImageOps.autocontrast(img)
    smooth = auto.filter(ImageFilter.MedianFilter(size=3))
    arr = np.asarray(smooth).astype(float)

    gy, gx = np.gradient(arr)
    edge = np.sqrt(gx * gx + gy * gy)
    intensity = float(edge.mean())
    contrast = float(arr.std())
    dark_ratio = float((arr < 90).mean())
    bright_ratio = float((arr > 190).mean())

    line_intensity = _level(intensity, 10.5, 17.5)
    contrast_level = _level(contrast, 32, 52)
    visibility_score = round(min(100, max(0, intensity * 3.2 + contrast * 0.75)), 1)

    # Görsel kalitesi düşükse yorum yine üretilir ama güven seviyesi düşer.
    if visibility_score >= 70:
        quality = 'İyi'
        trust = 'Orta/Yüksek'
    elif visibility_score >= 45:
        quality = 'Kullanılabilir'
        trust = 'Orta'
    else:
        quality = 'Zayıf'
        trust = 'Düşük/Orta'

    ana = (gates or {}).get('ana', {}).get('name', 'Ana Kapı')
    golge = (gates or {}).get('golge', {}).get('name', 'Gölge Kapı')
    destek = (gates or {}).get('destek', {}).get('name', 'Destek Kapısı')

    # Çizgi yorum kategorileri: Bunlar doğrudan çizgi tespiti değil, görüntü kalitesinden
    # çıkarılan sembolik ağırlıklandırmadır.
    head_line = 'belirgin' if contrast >= 46 else 'orta belirgin' if contrast >= 30 else 'zayıf görünür'
    heart_line = 'korumalı/temkinli ifade' if dark_ratio > 0.22 else 'daha açık ifade' if bright_ratio > 0.30 else 'dengeli ifade'
    life_line = 'enerjiyi dönem dönem yoğun kullanan yapı' if intensity >= 15 else 'enerjiyi daha kontrollü kullanan yapı'
    fate_line = 'hedef ve sorumluluk teması belirgin' if contrast >= 42 and intensity >= 12 else 'yön arayışı dönemsel çalışabilir'
    line_density_comment = {
        'Yüksek': 'Çizgilerin yoğun görünmesi, kişinin yaşadığı deneyimleri hafızasında ve karar sisteminde güçlü izlerle taşıyabileceğini gösterir.',
        'Orta': 'Çizgilerin orta yoğunlukta görünmesi, kişinin deneyimlerini hem duygusal hem zihinsel süzgeçten geçirdiğini; ancak bazı alanlarda seçici davrandığını gösterir.',
        'Düşük': 'Çizgilerin düşük görünmesi görsel kalitesinden kaynaklanabilir; daha yakın ve net fotoğrafla analiz güçlenir. Sembolik olarak kişi bazı konularda duygularını dışa açık göstermeyebilir.',
    }[line_intensity]

    blind_spots = []
    if line_intensity == 'Yüksek':
        blind_spots.append('Geçmiş deneyimlere fazla anlam yükleme ve yeni kararları eski izler üzerinden değerlendirme eğilimi.')
    if contrast_level == 'Yüksek':
        blind_spots.append('Zihinsel keskinlik artarken esneklik azalabilir; kişi haklı olduğu düşüncesine fazla tutunabilir.')
    if line_intensity == 'Düşük':
        blind_spots.append('Dışarıdan sakin veya net görünse de içerideki kararsızlıkları ifade etmeme eğilimi.')
    blind_spots.append(f'{ana} ile {golge} arasında çalışabilecek temel gölge: güçlü tarafı savunurken karşı sinyalleri geç fark etmek.')

    summary = (
        f"Avuç içi görüntüsü kalite düzeyi: {quality}. Çizgi belirginliği {line_intensity}, "
        f"kontrast {contrast_level}, görünürlük skoru {visibility_score}/100. "
        "Bu veri tek başına hüküm vermez; Sümer Kapıları, karakter motoru ve klasik harita ile birlikte çapraz okunur."
    )

    details = [
        f"**El/iz genel yapısı:** {line_density_comment}",
        f"**Baş çizgisi sembolik yorumu:** Görünüm {head_line}. Bu alan düşünce biçimi, karar öncesi analiz, zihinsel yoğunluk ve sabit fikir riskini yorumlamak için kullanılır. {contrast_level} kontrast, kişinin zihinsel olarak güçlü ayrım yapabileceğini; gölgede ise fazla kesin yargıya kayabileceğini gösterir.",
        f"**Kalp çizgisi sembolik yorumu:** Duygusal ifade alanı {heart_line} şeklinde okunur. Bu, kişinin ilişkilerde açıkça ifade etme mi yoksa önce güven arama mı eğiliminde olduğunu gösteren destekleyici bir veridir.",
        f"**Yaşam çizgisi sembolik yorumu:** {life_line}. Bu bölüm sağlık teşhisi değildir; kişinin dayanıklılık, tempo, yük alma ve dinlenme ihtiyacını sembolik olarak değerlendirir.",
        f"**Kader çizgisi sembolik yorumu:** {fate_line}. İş, yön, sorumluluk, kariyer ve hedef duygusu burada yorumlanır. Kesin olay tarihi vermez; hangi dönemlerde sorumluluk ve yön arayışının güçlenebileceğini Yaşam Döngüleri modülüyle birlikte okur.",
        f"**Venüs tepesi / ilişki enerjisi:** Kişinin yakınlık, bağ kurma, güven ve sevgi alışverişini nasıl yönettiği Kalp çizgisi ve Sümer Kapılarıyla çapraz okunmalıdır.",
        f"**Mars alanı / mücadele refleksi:** Baskı altında savunma, tartışma, direnç veya geri çekilme eğilimi bu alanla sembolik olarak yorumlanır. Bu sonuç {ana} ve {golge} temalarıyla birlikte değerlendirilmelidir.",
        f"**Ay alanı / bilinçaltı ve sezgi:** Kişinin kuruntu, sezgi, hayal gücü, gece düşünceleri ve geçmiş izleri nasıl taşıdığına dair destekleyici yorum verir.",
        f"**Çapraz doğrulama:** Avuç içi verisi {destek} desteğiyle birlikte okunduğunda, kişinin güçlü yanını hangi davranışla dengelemesi gerektiği daha netleşir.",
    ]

    return {
        'status': 'ok',
        'line_intensity': line_intensity,
        'head_line': 'Belirgin' if contrast >= 46 else 'Orta' if contrast >= 30 else 'Zayıf',
        'contrast_level': contrast_level,
        'contrast': round(contrast, 2),
        'edge_score': round(intensity, 2),
        'visibility_score': visibility_score,
        'quality': quality,
        'summary': summary,
        'details': details,
        'blind_spot_count': len(blind_spots),
        'blind_spots_from_palm': blind_spots,
        'trust': trust,
    }
