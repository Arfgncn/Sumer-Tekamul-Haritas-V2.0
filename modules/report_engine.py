from __future__ import annotations

def validation_block(title, sources, confidence='Orta'):
    marks='\n'.join([f'✓ {s}' for s in sources])
    return f"""
**Doğrulama Katmanı — {title}**

Kaynaklar:
{marks}

Güven Düzeyi: **{confidence}**
"""

def full_report(name, personal, gates, profile, mirror, palm, events, cycles):
    parts=[]
    parts.append(f'# Sümer Tekâmül Haritası™ V2.0\n\nDanışan: {name}\n')
    parts.append(f"## Kişisel Kod\nEbced: {personal['ebced']}\nÇekirdek: {personal['core']}\nEsma: {personal['esma']['name']} — {personal['esma']['theme']}\n")
    parts.append(f"## Sümer Kapıları\nAna Kapı: {gates['ana']['name']}\nDestek Kapısı: {gates['destek']['name']}\nGölge Kapısı: {gates['golge']['name']}\nTekâmül Kapısı: {gates['tekamul']['name']}\n")
    parts.append(f"## Karakter Analizi\n{profile['summary']}\n\nKarar refleksi: {profile['decision']}\nİlişki: {profile['relationship']}\nİş/Para: {profile['work_money']}\n")
    parts.append('## Bilinç Aynası\n'+'\n'.join([f'- {x}' for x in mirror['blind_spots']])+'\n')
    if palm.get('status')=='ok': parts.append('## Avuç İçi Analizi\n'+palm['summary']+'\n')
    parts.append('## Yaşam Döngüleri\n'+'\n'.join([f"- {c['Başlık']} ({c['Dönem']}): {c['Yorum']}" for c in cycles])+'\n')
    parts.append('## Göksel Rezonans\n'+'\n'.join([f"- {e['Tarih']} {e['Olay']}: {e['Tema']}. Dikkat: {e['Dikkat']}" for e in events])+'\n')
    parts.append(validation_block('Genel Karakter Okuması',['Ebced','Doğum Kökü','Sümer Kapısı','Karakter Motoru','Avuç İçi Analizi' if palm.get('status')=='ok' else 'Avuç içi yüklenmedi'], 'Yüksek' if palm.get('status')=='ok' else 'Orta'))
    return '\n'.join(parts)
