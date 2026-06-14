from __future__ import annotations

def character_profile(gates:dict, core:int, esma:dict)->dict:
    ana = gates['ana']; golge = gates['golge']; destek = gates['destek']
    decision = {
        1:'önce anlamaya, sonra karar vermeye çalışır; fazla düşünürse fırsatı kaçırabilir',
        2:'baskı altında kontrolü ele almak ister; sabır ve yumuşak güç geliştirmelidir',
        3:'kararlarını anlatma ve gerekçelendirme ihtiyacı duyar; bazen dinlemekten çok konuşabilir',
        4:'güven hissetmeden adım atmakta zorlanır; geçmiş deneyimler bugünkü kararı etkileyebilir',
        5:'başkalarının ihtiyacını önceleyebilir; kendi sınırını koruması gerekir',
        6:'plan, düzen ve güvence arar; esneklik geliştirmesi faydalıdır',
        7:'hızlı karar ve görünür sonuç ister; egosal tepkilere dikkat etmelidir',
        8:'krizi dönüştürme gücü yüksektir; kopuşları yönetmeyi öğrenmelidir',
        9:'detay ve veri arar; aşırı şüphe kararı geciktirebilir',
        10:'adil olmak ister; fakat bazen fazla yargılayıcı olabilir',
        11:'geleceği düşünür; fikri uygulamaya indirmek için disiplin gerekir',
        12:'sezgiyle karar verir; sınır ve netlik ihtiyacı vardır',
    }[ana['no']]
    return {
        'summary': f"Ana yapınız {ana['name']} üzerinden çalışıyor. Bu yapı {ana['theme']} alanını güçlendirir. İsim frekansınızda {esma.get('name')} teması ve doğum kökü {core} birlikte değerlendirildiğinde, karakterinizin ana dersi enerjinizi bilinçli yönlendirmek ve gölge reflekslerinizi fark etmektir.",
        'decision': decision,
        'relationship': f"İlişkilerde {ana['name']} kişinin kendini nasıl açtığını belirler. {golge['name']} gölgeye düştüğünde savunma, mesafe, kontrol veya fazla fedakârlık ortaya çıkabilir.",
        'work_money': f"İş ve para alanında {destek['name']} destekleyici kapıdır. Fırsatlar geldiğinde {destek['advice']}",
        'stress': f"Stres altında {golge['name']} aktifleşebilir. Bu alanın gölgesi: {golge['shadow']}. Tepki vermeden önce bekleme ve ikinci değerlendirme önerilir.",
    }

def consciousness_mirror(gates:dict, palm:dict|None=None)->dict:
    ana = gates['ana']; golge = gates['golge']
    blind = [
        f"Kendinizi {ana['theme']} alanında güçlü görebilirsiniz; ancak bu güç bazen {golge['shadow']} şeklinde çalışabilir.",
        "Haklı olduğunuzdan emin olduğunuz konularda karşı görüşü yeterince dinlememe eğilimi oluşabilir.",
        "Bir davranışı mantıklı gerekçelerle savunurken, altında duygusal korunma ihtiyacı olabilir.",
    ]
    if palm and palm.get('blind_spots_from_palm'):
        for item in palm.get('blind_spots_from_palm', [])[:4]:
            blind.append('Avuç içi destekli kör nokta: ' + item)
    elif palm and palm.get('line_intensity','Orta') == 'Yüksek':
        blind.append('Avuç içindeki belirgin çizgi yoğunluğu, zihinsel ve duygusal izlerin güçlü çalıştığını; bazı konularda geçmiş deneyimlere fazla tutunma eğilimini destekleyebilir.')
    if palm and palm.get('head_line','Orta') == 'Belirgin':
        blind.append('Baş çizgisi belirginliği, düşünce gücünü destekler; gölge tarafında fazla analiz nedeniyle karar gecikmesi oluşabilir.')
    return {
        'title':'Bilinç Aynası',
        'blind_spots': blind,
        'inner_conflict': 'İstediğiniz şey ile yaptığınız şey arasında zaman zaman fark olabilir. Özgürlük isterken güvence aramak, ilerlemek isterken kontrolü bırakmamak bu çelişkinin örnekleridir.',
        'advice': 'Bu bölüm yargılamak için değil, kişinin kendi kendine sormadığı soruları görünür kılmak için tasarlanmıştır.'
    }
