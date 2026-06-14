from __future__ import annotations
from datetime import date

def life_cycles(birth_date:date, core:int, gates:dict):
    y = date.today().year
    anchor = birth_date.year + 28 + core
    relation_start = y + ((gates['ana']['no'] + core) % 3) + 1
    money_start = y + ((gates['destek']['no'] + core) % 4) + 2
    inner_start = y + ((gates['golge']['no'] + core) % 2) + 1
    return [
        {'Başlık':'İlişki Potansiyeli Döngüsü','Dönem':f'{relation_start}-{relation_start+3}','Yorum':'Bu aralıkta ilişki, ortaklık, güven ve bağ kurma temaları daha görünür olabilir. Kesin evlilik tarihi değil; ilişki kararlarının önem kazanabileceği bir potansiyel dönemdir.'},
        {'Başlık':'İlişki Kararı Riski','Dönem':f'{inner_start} ikinci yarı','Yorum':'Bu dönemde duygusal kararlar hızlanabilir. Beklentiler yazılı ve açık konuşulmadan kesin karar verilmemesi önerilir.'},
        {'Başlık':'Maddi Fırsat Döngüsü','Dönem':f'{money_start}-{money_start+3}','Yorum':'Üretim, iş, gelir modeli veya yeni kaynak oluşturma alanında fırsat potansiyeli artabilir. Fırsat dönemlerinde dahi sözleşme ve hesap kontrolü yapılmalıdır.'},
        {'Başlık':'İçe Dönüş ve Yeniden Değerlendirme','Dönem':f'{y+1}-{y+2}','Yorum':'Kişi bu dönemde eski kararlarını, ilişkilerini ve yönünü tekrar değerlendirme ihtiyacı hissedebilir. Bu dönem kapanış ve sadeleşme için destekleyicidir.'},
    ]
