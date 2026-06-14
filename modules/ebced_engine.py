from __future__ import annotations

EBCED = {
    'ا': 1, 'أ': 1, 'إ': 1, 'آ': 1, 'ب': 2, 'ج': 3, 'چ': 3, 'د': 4,
    'ه': 5, 'ة': 5, 'و': 6, 'ؤ': 6, 'ز': 7, 'ح': 8, 'ط': 9,
    'ي': 10, 'ى': 10, 'ئ': 10, 'ك': 20, 'گ': 20, 'ل': 30, 'م': 40,
    'ن': 50, 'س': 60, 'ع': 70, 'ف': 80, 'ص': 90, 'ق': 100,
    'ر': 200, 'ش': 300, 'ت': 400, 'ث': 500, 'خ': 600, 'ذ': 700,
    'ض': 800, 'ظ': 900, 'غ': 1000, 'پ': 2,
}

TR_AR_TABLE = {
    'a':'ا','b':'ب','c':'ج','ç':'چ','d':'د','e':'ه','f':'ف','g':'گ','ğ':'غ','h':'ه',
    'ı':'ى','i':'ي','j':'ج','k':'ك','l':'ل','m':'م','n':'ن','o':'و','ö':'و','p':'پ',
    'r':'ر','s':'س','ş':'ش','t':'ت','u':'و','ü':'و','v':'و','y':'ي','z':'ز',' ':' '
}

ESMA = [
    ('Allah', 'birlik ve öz merkez'), ('Er-Rahman', 'merhamet ve genişlik'), ('Er-Rahim', 'şefkat ve yakınlık'),
    ('El-Melik', 'yönetim ve düzen'), ('El-Kuddus', 'arınma ve safiyet'), ('Es-Selam', 'barış ve güven'),
    ('El-Mümin', 'iman ve güven verme'), ('El-Müheymin', 'koruma ve gözetim'), ('El-Aziz', 'izzet ve güç'),
    ('El-Cebbar', 'onarım ve zorlayıcı güç'), ('El-Mütekebbir', 'büyüklük ve vakar'), ('El-Halik', 'yaratma'),
    ('El-Bari', 'şekillendirme'), ('El-Musavvir', 'tasarım ve suret'), ('El-Gaffar', 'bağışlama'),
    ('El-Kahhar', 'aşma ve yenme'), ('El-Vehhab', 'bağış ve armağan'), ('Er-Rezzak', 'rızık ve kaynak'),
    ('El-Fettah', 'kapı açma'), ('El-Alim', 'bilgi'), ('El-Kabid', 'daraltma'), ('El-Basit', 'genişletme'),
    ('El-Hafid', 'indirme'), ('Er-Rafi', 'yükseltme'), ('El-Muizz', 'değer ve itibar'), ('El-Müzill', 'egoyu arındırma'),
    ('Es-Semi', 'duyma'), ('El-Basir', 'görme'), ('El-Hakem', 'hüküm'), ('El-Adl', 'adalet'),
    ('El-Latif', 'incelik'), ('El-Habir', 'iç bilgi'), ('El-Halim', 'sükûnet'), ('El-Azim', 'büyüklük'),
    ('El-Gafur', 'bağışlayıcılık'), ('Eş-Şekur', 'şükür'), ('El-Aliyy', 'yücelik'), ('El-Kebir', 'geniş güç'),
    ('El-Hafiz', 'koruma'), ('El-Mukit', 'besleme'), ('El-Hasib', 'hesap'), ('El-Celil', 'heybet'),
    ('El-Kerim', 'cömertlik'), ('Er-Rakib', 'gözetim'), ('El-Mucib', 'cevap'), ('El-Vasi', 'genişlik'),
    ('El-Hakim', 'hikmet'), ('El-Vedud', 'sevgi'), ('El-Mecid', 'şeref'), ('El-Bais', 'uyanış'),
    ('Eş-Şehid', 'tanıklık'), ('El-Hakk', 'hakikat'), ('El-Vekil', 'dayanak'), ('El-Kaviyy', 'güç'),
    ('El-Metin', 'sağlamlık'), ('El-Veliyy', 'dostluk'), ('El-Hamid', 'övgü'), ('El-Muhsi', 'sayma'),
    ('El-Mubdi', 'başlatma'), ('El-Muid', 'döndürme'), ('El-Muhyi', 'canlandırma'), ('El-Mumit', 'sonlandırma'),
    ('El-Hayy', 'yaşam'), ('El-Kayyum', 'ayakta tutma'), ('El-Vacid', 'bulma'), ('El-Macid', 'üstünlük'),
    ('El-Vahid', 'tekillik'), ('Es-Samed', 'ihtiyaçsızlık'), ('El-Kadir', 'kudret'), ('El-Muktedir', 'yetkin güç'),
    ('El-Mukaddim', 'öne alma'), ('El-Muahhir', 'geri bırakma'), ('El-Evvel', 'başlangıç'), ('El-Ahir', 'son'),
    ('Ez-Zahir', 'görünürlük'), ('El-Batin', 'iç gerçek'), ('El-Vali', 'yönetim'), ('El-Müteali', 'aşkınlık'),
    ('El-Berr', 'iyilik'), ('Et-Tevvab', 'dönüş'), ('El-Müntekim', 'denge alma'), ('El-Afüvv', 'affediş'),
    ('Er-Rauf', 'şefkat'), ('Malikül Mülk', 'mülk ve sorumluluk'), ('Zülcelal vel İkram', 'celal ve ikram'),
    ('El-Muksit', 'adil paylaşım'), ('El-Cami', 'birleştirme'), ('El-Gani', 'zenginlik'), ('El-Muğni', 'yeterlilik'),
    ('El-Mani', 'engel ve koruma'), ('Ed-Darr', 'zorlayıcı ders'), ('En-Nafi', 'fayda'), ('En-Nur', 'ışık'),
    ('El-Hadi', 'rehberlik'), ('El-Bedi', 'özgün yaratım'), ('El-Baki', 'kalıcılık'), ('El-Varis', 'miras'),
    ('Er-Reşid', 'doğru yol'), ('Es-Sabur', 'sabır')
]

def auto_arabic_name(name: str) -> str:
    return ''.join(TR_AR_TABLE.get(ch.lower(), ch) for ch in (name or '')).strip()

def digital_root(n: int) -> int:
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

def calculate_ebced(arabic_name: str) -> dict:
    rows = []
    total = 0
    for ch in arabic_name or '':
        if ch.strip() == '':
            continue
        val = EBCED.get(ch, 0)
        total += val
        rows.append({'Harf': ch, 'Değer': val})
    root = digital_root(total) if total else 0
    idx = (total - 1) % len(ESMA) if total else 0
    name, theme = ESMA[idx]
    return {'arabic_name': arabic_name, 'ebced': total, 'core': root, 'table': rows, 'esma': {'name': name, 'theme': theme}}

def birth_root_from_date(d) -> int:
    s = f'{d.year:04d}{d.month:02d}{d.day:02d}'
    return digital_root(sum(int(x) for x in s))
