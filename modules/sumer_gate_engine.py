from __future__ import annotations
from dataclasses import dataclass

GATES = [
    {'no':1,'name':'Bilgelik Kapısı','theme':'öğrenmek, gözlemlemek, hakikati ayıklamak','gift':'derin sezgi, sabır ve doğru bilgiye ulaşma','shadow':'aşırı düşünmek, kararsız kalmak, bilgiyi eyleme dönüştürememek','advice':'bilgiyi biriktirmekle kalma; sadeleştir ve uygulanabilir bir adıma dönüştür.'},
    {'no':2,'name':'Güç Kapısı','theme':'irade, otorite, dayanıklılık ve mücadele','gift':'baskı altında ayakta kalma ve karar alma','shadow':'kontrol ihtiyacı, sertleşme, güç savaşına girme','advice':'gücünü baskı kurmak için değil, düzen kurmak için kullan.'},
    {'no':3,'name':'Öğretmen Kapısı','theme':'bilgi aktarmak, açıklamak, yol göstermek','gift':'anlatma, öğretme ve insanları bilinçlendirme','shadow':'her şeyi bildiğini sanmak, karşı tarafı dinlememek','advice':'öğretirken önce dinle; bilgi karşı tarafın seviyesine inince şifaya dönüşür.'},
    {'no':4,'name':'Koruyucu Kapısı','theme':'güvenlik, aile, aidiyet ve sadakat','gift':'koruma, sahiplenme, sıcak alan oluşturma','shadow':'aşırı sahiplenme, alınganlık, geçmişe tutunma','advice':'korumak ile kontrol etmek arasındaki çizgiyi fark et.'},
    {'no':5,'name':'Şifacı Kapısı','theme':'iyileştirmek, destek olmak, duygusal onarım','gift':'başkalarının yükünü sezme ve yarayı görme','shadow':'kendini ihmal etmek, kurtarıcı rolüne sıkışmak','advice':'şifa vermeden önce kendi sınırını ve enerjini koru.'},
    {'no':6,'name':'Kurucu Kapısı','theme':'sistem kurmak, düzen oluşturmak, yapı inşa etmek','gift':'plan, organizasyon ve kalıcı temel oluşturma','shadow':'katılık, mükemmeliyetçilik, esneklik kaybı','advice':'sistemi insan için kur; insanı sisteme kurban etme.'},
    {'no':7,'name':'Lider Kapısı','theme':'öncülük, cesaret, görünür karar','gift':'insanları harekete geçirme ve yön verme','shadow':'ego, yalnız karar, takdir ihtiyacı','advice':'liderlik yalnız yürümek değil, doğru insanları doğru yerde tutmaktır.'},
    {'no':8,'name':'Dönüştürücü Kapısı','theme':'krizden yenilenme, değişim, yeniden doğuş','gift':'zor süreçlerden güç üretme','shadow':'yıkıcılık, kopuş, intikam hissi','advice':'eskiyi yıkmadan önce yeniyi nasıl kuracağını tasarla.'},
    {'no':9,'name':'Araştırmacı Kapısı','theme':'derin analiz, sırları çözmek, görünmeyeni anlamak','gift':'detay, strateji, sezgisel araştırma','shadow':'takıntı, kuşku, zihinsel kapanma','advice':'her şüpheyi hakikat sanma; veriyle doğrula.'},
    {'no':10,'name':'Adalet Kapısı','theme':'denge, hak, ölçü, etik karar','gift':'adil değerlendirme ve arabuluculuk','shadow':'yargılayıcılık, katı doğruculuk, taraf seçme','advice':'haklı olmak kadar dengeli kalmak da önemlidir.'},
    {'no':11,'name':'Vizyon Kapısı','theme':'gelecek, yenilik, farklı düşünme','gift':'öngörü, teknoloji, sıra dışı fikir üretme','shadow':'gerçeklikten kopmak, dağınık hedefler','advice':'vizyonu takvime, bütçeye ve küçük adımlara bağla.'},
    {'no':12,'name':'Ruh Kapısı','theme':'maneviyat, anlam, teslimiyet ve iç rehberlik','gift':'sezgi, empati, ruhsal derinlik','shadow':'dünyadan kaçış, sınır kaybı, belirsizlik','advice':'maneviyatı sorumluluktan kaçış değil, bilinçli eylem için kullan.'},
]

def gate_by_no(no:int)->dict:
    return GATES[(no-1)%12]

def analyze_sumer_gates(ebced:int, birth_root:int, name:str='') -> dict:
    base = ebced + birth_root * 7 + len(name or '')
    ana_no = (base % 12) + 1
    destek_no = ((ana_no + birth_root + 2 - 1) % 12) + 1
    golge_no = ((ana_no + 5 - 1) % 12) + 1
    tekamul_no = ((ana_no + 8 - 1) % 12) + 1
    return {
        'ana': gate_by_no(ana_no),
        'destek': gate_by_no(destek_no),
        'golge': gate_by_no(golge_no),
        'tekamul': gate_by_no(tekamul_no),
        'all_gates': GATES,
    }

def gates_markdown(gates:dict)->str:
    a,d,g,t = gates['ana'], gates['destek'], gates['golge'], gates['tekamul']
    return f"""
### Ana Kapı: {a['name']}
**Tema:** {a['theme']}  
**Hediye:** {a['gift']}  
**Gölge:** {a['shadow']}  
**Öneri:** {a['advice']}

### Destek Kapısı: {d['name']}
Bu kapı kişinin zorlandığında güç alabileceği tamamlayıcı alandır. {d['advice']}

### Gölge Kapısı: {g['name']}
Bu kapı bilinçsiz çalıştığında kişinin tekrar eden hatalarını görünür kılar. {g['shadow']} alanına dikkat edilmelidir.

### Tekâmül Kapısı: {t['name']}
Bu kapı kişinin uzun vadede geliştirmesi gereken yönü gösterir. {t['advice']}
"""
