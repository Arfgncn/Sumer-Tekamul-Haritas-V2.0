from __future__ import annotations
from datetime import date, timedelta
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

SIGNS = ['Koç','Boğa','İkizler','Yengeç','Aslan','Başak','Terazi','Akrep','Yay','Oğlak','Kova','Balık']
ELEMENT = {'Koç':'Ateş','Aslan':'Ateş','Yay':'Ateş','Boğa':'Toprak','Başak':'Toprak','Oğlak':'Toprak','İkizler':'Hava','Terazi':'Hava','Kova':'Hava','Yengeç':'Su','Akrep':'Su','Balık':'Su'}
MODALITY = {'Koç':'Öncü','Yengeç':'Öncü','Terazi':'Öncü','Oğlak':'Öncü','Boğa':'Sabit','Aslan':'Sabit','Akrep':'Sabit','Kova':'Sabit','İkizler':'Değişken','Başak':'Değişken','Yay':'Değişken','Balık':'Değişken'}
SYMBOL = {'Güneş':'☉','Ay':'☽','Merkür':'☿','Venüs':'♀','Mars':'♂','Jüpiter':'♃','Satürn':'♄','Uranüs':'♅','Neptün':'♆','Plüton':'♇','Kuzey Ay Düğümü':'☊','Lilith':'⚸'}
PLANETS = list(SYMBOL.keys())

def sign_from_longitude(lon:float):
    lon = lon % 360
    idx = int(lon//30)
    deg = lon - idx*30
    return SIGNS[idx], deg

def format_degree(deg:float):
    d = int(deg); m = int(round((deg-d)*60))
    if m == 60: d += 1; m = 0
    return f"{d}°{m:02d}'"

def _house_of_longitude(lonp, cusps):
    for i in range(12):
        start = cusps[i] % 360; end = cusps[(i+1)%12] % 360
        if start < end:
            if start <= lonp < end: return i+1
        else:
            if lonp >= start or lonp < end: return i+1
    return 1

def natal_chart(d, time_text, lat, lon, utc=3):
    try:
        import swisseph as swe
    except Exception as e:
        raise RuntimeError('Swiss Ephemeris yüklenemedi. Streamlit deploy için Python 3.11 seçilmeli.') from e
    hour, minute = [int(x) for x in time_text.split(':')]
    ut_hour = hour + minute/60 - float(utc)
    jd = swe.julday(d.year, d.month, d.day, ut_hour)
    planet_ids = {'Güneş':swe.SUN,'Ay':swe.MOON,'Merkür':swe.MERCURY,'Venüs':swe.VENUS,'Mars':swe.MARS,'Jüpiter':swe.JUPITER,'Satürn':swe.SATURN,'Uranüs':swe.URANUS,'Neptün':swe.NEPTUNE,'Plüton':swe.PLUTO,'Kuzey Ay Düğümü':swe.MEAN_NODE,'Lilith':swe.MEAN_APOG}
    cusps, ascmc = swe.houses(jd, float(lat), float(lon), b'P')
    asc = ascmc[0] % 360
    rows=[]
    for p in PLANETS:
        lonp = swe.calc_ut(jd, planet_ids[p])[0][0] % 360
        sign, deg = sign_from_longitude(lonp)
        rows.append({'Sembol':SYMBOL[p],'Gezegen':p,'Burç':sign,'Derece':format_degree(deg),'Ev':_house_of_longitude(lonp,cusps),'Element':ELEMENT[sign],'Modalite':MODALITY[sign],'Boylam':round(lonp,2),'Kaynak':'Swiss Ephemeris'})
    asc_sign, asc_deg = sign_from_longitude(asc)
    triad = {'Güneş':rows[0]['Burç'],'Ay':rows[1]['Burç'],'Yükselen':asc_sign,'Yükselen Derece':format_degree(asc_deg),'ASC Boylam':round(asc,2),'Hesap':'Swiss Ephemeris'}
    return pd.DataFrame(rows), triad

def aspects(chart):
    defs=[(0,'Kavuşum','Yoğun'),(60,'Altmışlık','Destek'),(90,'Kare','Dikkat'),(120,'Üçgen','Destek'),(150,'Quincunx','Ayar'),(180,'Karşıt','Dikkat')]
    rows=[]
    for i in range(len(chart)):
        for j in range(i+1,len(chart)):
            a=float(chart.iloc[i]['Boylam']); b=float(chart.iloc[j]['Boylam'])
            diff=min(abs(a-b),360-abs(a-b))
            for deg,name,effect in defs:
                orb=abs(diff-deg)
                if orb<=5:
                    rows.append({'Gezegen 1':chart.iloc[i]['Gezegen'],'Açı':name,'Gezegen 2':chart.iloc[j]['Gezegen'],'Orb':round(orb,2),'Güç':round(max(0,100-orb*18),1),'Etki':effect})
    return pd.DataFrame(rows).sort_values('Güç',ascending=False) if rows else pd.DataFrame(columns=['Gezegen 1','Açı','Gezegen 2','Orb','Güç','Etki'])

def draw_chart(chart, name, asc_longitude=None):
    fig, ax = plt.subplots(figsize=(8,8), subplot_kw={'projection':'polar'})
    ax.set_theta_direction(-1)
    # ASC solda başlayacak: ASC boylamı 180 dereceye yerleştiriliyor.
    offset = np.pi + (float(asc_longitude or 0) * np.pi/180)
    ax.set_theta_offset(offset)
    ax.set_yticklabels([]); ax.set_xticklabels([]); ax.grid(False)
    theta=np.linspace(0,2*np.pi,720)
    for r,lw in [(0.32,1),(0.58,1),(0.82,1.2),(1.0,2)]: ax.plot(theta,np.ones_like(theta)*r,linewidth=lw)
    for i,s in enumerate(SIGNS):
        th=2*np.pi*i/12
        ax.plot([th,th],[0.32,1.0],linewidth=.7)
        ax.text(th+np.pi/12,1.08,s,ha='center',va='center',fontsize=10,fontweight='bold')
    for _, row in chart.iterrows():
        th=2*np.pi*(float(row['Boylam'])/360)
        ax.text(th,.72,row['Sembol'],fontsize=18,ha='center',va='center')
    ax.text(0,1.18,'ASC / 1. Ev başlangıcı',ha='center',va='center',fontsize=9)
    ax.set_title(f'{name or "Danışan"} - Klasik Harita', fontsize=15, pad=22)
    return fig

def moon_phase_and_retro_window(today:date|None=None, days:int=90):
    # Hassas astronomik transit motorunun basit v2 takvimi. Swiss ephemeris ile Ay-Güneş açı farkı üzerinden Yeniay/Dolunay pencereleri çıkarılır.
    import swisseph as swe
    today = today or date.today()
    events=[]
    prev_new=False; prev_full=False
    for k in range(days):
        d=today+timedelta(days=k)
        jd=swe.julday(d.year,d.month,d.day,12)
        sun=swe.calc_ut(jd,swe.SUN)[0][0]%360; moon=swe.calc_ut(jd,swe.MOON)[0][0]%360
        diff=abs((moon-sun+180)%360-180)
        new = diff < 8
        full = abs(diff-180) < 8
        if new and not prev_new:
            events.append({'Tarih':d.isoformat(),'Olay':'Yeniay penceresi','Tema':'başlangıç, niyet, yeni sayfa','Dikkat':'acele karar yerine sade niyet belirleme'})
        if full and not prev_full:
            events.append({'Tarih':d.isoformat(),'Olay':'Dolunay penceresi','Tema':'duygusal görünürlük, tamamlanma, yüzleşme','Dikkat':'tartışmalardan uzak durma, sakinleşmeden karar vermeme'})
        prev_new, prev_full = new, full
    return events[:10]
