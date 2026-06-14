from __future__ import annotations
import base64
from datetime import date
from pathlib import Path
import streamlit as st
import pandas as pd

from modules.ebced_engine import auto_arabic_name, calculate_ebced, birth_root_from_date
from modules.sumer_gate_engine import analyze_sumer_gates, gates_markdown, GATES
from modules.astro_engine import natal_chart, aspects, draw_chart, moon_phase_and_retro_window
from modules.character_engine import character_profile, consciousness_mirror
from modules.palm_engine import analyze_palm_image
from modules.life_cycle_engine import life_cycles
from modules.decision_engine import answer_question
from modules.report_engine import full_report, validation_block

st.set_page_config(page_title='Sümer Tekâmül Haritası™ V2.0', layout='wide')

st.markdown('''
<style>
.stApp {background: linear-gradient(135deg,#050A18,#101827 55%,#231609); color:#F7F1DF;}
section[data-testid="stSidebar"] {background: rgba(5,10,24,.96);}
.card {border:1px solid rgba(212,176,98,.55); background:rgba(10,20,45,.80); border-radius:18px; padding:18px; margin:10px 0;}
.gold {color:#D4B062; font-weight:800;}
h1,h2,h3 {font-weight:900;}
</style>
''', unsafe_allow_html=True)

st.sidebar.title('Kişisel Bilgiler')

CITY_COORDS = {
    'Seçiniz': (41.0082, 28.9784, 3.0),
    'İstanbul': (41.0082, 28.9784, 3.0),
    'Ankara': (39.9334, 32.8597, 3.0),
    'İzmir': (38.4237, 27.1428, 3.0),
    'Bursa': (40.1826, 29.0665, 3.0),
    'Antalya': (36.8969, 30.7133, 3.0),
    'Adana': (37.0000, 35.3213, 3.0),
    'Konya': (37.8746, 32.4932, 3.0),
    'Zonguldak': (41.4564, 31.7987, 3.0),
    'Samsun': (41.2867, 36.3300, 3.0),
    'Trabzon': (41.0027, 39.7168, 3.0),
    'Diyarbakır': (37.9144, 40.2306, 3.0),
    'Gaziantep': (37.0662, 37.3833, 3.0),
    'Kayseri': (38.7205, 35.4826, 3.0),
    'Eskişehir': (39.7667, 30.5256, 3.0),
}

def parse_tr_date(text: str):
    text = (text or '').strip()
    for fmt in ('%d.%m.%Y', '%Y-%m-%d'):
        try:
            from datetime import datetime
            return datetime.strptime(text, fmt).date()
        except Exception:
            pass
    return None

name = st.sidebar.text_input('Ad Soyad', value='', placeholder='Adınızı soyadınızı yazın')
arabic_manual = st.sidebar.text_input('Ad-soyad Arapça yazımı / otomatik', value='', placeholder='Boş bırakırsanız otomatik oluşturulur')
auto_arabic = auto_arabic_name(name) if name.strip() else ''
arabic = arabic_manual.strip() or auto_arabic
if auto_arabic:
    st.sidebar.caption(f'Otomatik Arapça: {auto_arabic}')

birth_date_text = st.sidebar.text_input('Doğum tarihi', value='', placeholder='Örn: 30.10.1979')
birth_date = parse_tr_date(birth_date_text)
time_txt = st.sidebar.text_input('Doğum saati', value='', placeholder='Örn: 07:30', help='Sümer Tekâmül sistemi doğum saatine bağımlı değildir; klasik harita için kullanılır.')
place = st.sidebar.selectbox('Doğum yeri / il', list(CITY_COORDS.keys()), index=0)
lat, lon, utc = CITY_COORDS.get(place, CITY_COORDS['İstanbul'])

if not name.strip() or not birth_date:
    st.title('Sümer Tekâmül Haritası™ V2.1')
    st.info('Analizi başlatmak için sol panelden en az Ad Soyad ve Doğum Tarihi alanlarını doldurun. Doğum tarihi örneği: 30.10.1979')
    st.stop()

if not time_txt.strip():
    time_txt = '12:00'

st.title('Sümer Tekâmül Haritası™ V2.1')
st.caption('Yaratılış Kodu • Sümer Kapıları • Bilinç Aynası • Göksel Rezonans • Karar Rehberi')
st.markdown('<div class="card">Bu sistem kesin gelecek hükmü vermez. Kişinin karakter eğilimlerini, karar reflekslerini, kör noktalarını ve olası yaşam yollarını görünür kılmayı amaçlar.</div>', unsafe_allow_html=True)

try:
    eb = calculate_ebced(arabic)
    root = birth_root_from_date(birth_date)
    gates = analyze_sumer_gates(eb['ebced'], root, name)
    profile = character_profile(gates, eb['core'], eb['esma'])
except Exception as e:
    st.error(f'Kişisel kod motoru çalışmadı: {e}')
    st.stop()

# Klasik harita güvenli şekilde hesaplanır. Hata varsa program kapanmaz; yanlış veri üretmez.
chart = pd.DataFrame(); asp = pd.DataFrame(); triad = {'Hesap':'Hesaplanamadı'}
classic_error = None
try:
    chart, triad = natal_chart(birth_date, time_txt, lat, lon, utc)
    asp = aspects(chart)
except Exception as e:
    classic_error = str(e)

palm_file = None
camera_file = None

# Palm analiz girişini yan panelde değil, sekmede alacağız. Varsayılan boş.
palm_result = st.session_state.get('palm_result', {'status':'empty','summary':'Avuç içi görseli yüklenmedi.', 'details': [], 'blind_spot_count': 0, 'blind_spots_from_palm': []})
mirror = consciousness_mirror(gates, palm_result)
cycles = life_cycles(birth_date, eb['core'], gates)
try:
    events = moon_phase_and_retro_window(date.today(), 120)
except Exception:
    events = []

personal = {'ebced': eb['ebced'], 'core': eb['core'], 'esma': eb['esma']}

tabs = st.tabs([
    '1 Kişisel Kod', '2 Sümer Kapıları', '3 Klasik Harita', '4 Karakter Analizi',
    '5 Bilinç Aynası', '6 Avuç İçi Analizi', '7 Göksel Rezonans', '8 Yaşam Döngüleri',
    '9 Karar Rehberi', '10 Olasılık Yolları', '11 Tam Rapor'
])

with tabs[0]:
    st.header('Kişisel Kod')
    c1,c2,c3,c4 = st.columns(4)
    c1.metric('Ebced', eb['ebced'])
    c2.metric('Çekirdek', eb['core'])
    c3.metric('Doğum Kökü', root)
    c4.metric('Esma', eb['esma']['name'])
    st.markdown(f"""
<div class='card'><b>İsim Frekansı:</b> {eb['esma']['name']} — {eb['esma']['theme']}<br><br>
<b>Yorum:</b> İsim frekansı kişinin kendini ifade etme biçimini, değer algısını ve hayatta hangi temalarla daha sık sınanabileceğini gösteren sembolik bir anahtardır.</div>
""", unsafe_allow_html=True)
    st.subheader('Ebced Harf Tablosu')
    st.dataframe(pd.DataFrame(eb['table']), use_container_width=True)
    st.markdown(validation_block('Kişisel Kod', ['Arapça isim yazımı', 'Ebced toplamı', 'Doğum kökü'], 'Orta/Yüksek'))

with tabs[1]:
    st.header('Sümer Kapıları')
    st.markdown(gates_markdown(gates))
    st.subheader('12 Kapının Tam Listesi')
    st.dataframe(pd.DataFrame(GATES)[['no','name','theme','gift','shadow','advice']], use_container_width=True)
    st.markdown(validation_block('Sümer Kapıları', ['Ebced', 'Doğum kökü', 'İsim uzunluğu', '12 Kapı modeli'], 'Orta'))

with tabs[2]:
    st.header('Klasik Harita')
    if classic_error:
        st.error('Klasik harita hesaplanamadı. Yanlış veri gösterilmedi.')
        st.code(classic_error)
    else:
        st.caption(f"Hesap kaynağı: {triad.get('Hesap')} | Güneş {triad.get('Güneş')} / Ay {triad.get('Ay')} / Yükselen {triad.get('Yükselen')} {triad.get('Yükselen Derece','')}")
        st.pyplot(draw_chart(chart, name, triad.get('ASC Boylam')))
        st.subheader('Doğum Haritası Cetveli')
        st.dataframe(chart, use_container_width=True)
        st.subheader('Açı Tablosu')
        st.dataframe(asp, use_container_width=True)
        st.markdown(validation_block('Klasik Harita', ['Swiss Ephemeris', 'Doğum tarihi', 'Doğum saati', 'Doğum yeri koordinatı'], 'Yüksek'))

with tabs[3]:
    st.header('Karakter Analizi')
    st.markdown(f"""
<div class='card'><span class='gold'>Genel Özet</span><br>{profile['summary']}</div>
<div class='card'><span class='gold'>Karar Verme Şekli</span><br>{profile['decision']}</div>
<div class='card'><span class='gold'>İlişki Davranışı</span><br>{profile['relationship']}</div>
<div class='card'><span class='gold'>İş ve Para Refleksi</span><br>{profile['work_money']}</div>
<div class='card'><span class='gold'>Stres/Kriz Davranışı</span><br>{profile['stress']}</div>
""", unsafe_allow_html=True)
    st.markdown(validation_block('Karakter Analizi', ['Sümer Ana Kapı', 'Gölge Kapı', 'Destek Kapı', 'Esma frekansı'], 'Orta/Yüksek'))

with tabs[4]:
    st.header('Bilinç Aynası')
    mirror = consciousness_mirror(gates, palm_result)
    st.markdown('<div class="card"><b>Bu bölüm kişinin kendine sormadığı soruları görünür kılmak için tasarlanmıştır. Yargı üretmez; farkındalık üretir.</b></div>', unsafe_allow_html=True)
    for i, spot in enumerate(mirror['blind_spots'], start=1):
        st.markdown(f"<div class='card'><span class='gold'>Kör Nokta {i}</span><br>{spot}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><span class='gold'>İç Çelişki</span><br>{mirror['inner_conflict']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><span class='gold'>Gelişim Önerisi</span><br>{mirror['advice']}</div>", unsafe_allow_html=True)
    st.markdown(validation_block('Bilinç Aynası', ['Sümer Gölge Kapısı', 'Karakter Motoru', 'Avuç içi yüklendiyse çizgi yoğunluğu'], 'Orta'))

with tabs[5]:
    st.header('Avuç İçi Analizi')
    st.info('Fotoğraf yükleyebilir veya kamerayla çekebilirsiniz. Bu analiz tıbbi teşhis veya kesin kader yorumu değildir; karakter eğilimleri için destekleyici sembolik katmandır.')
    source = st.radio('Görsel kaynağı', ['Fotoğraf yükle', 'Kamerayla çek'], horizontal=True)
    palm_file = None
    camera_file = None
    if source == 'Fotoğraf yükle':
        palm_file = st.file_uploader('Avuç içi fotoğrafı yükle', type=['jpg','jpeg','png'])
    else:
        st.warning('Kamera yalnızca bu seçenek seçildiğinde açılır. Net sonuç için avuç içini ekrana yakın, ışıklı ve düz tutun.')
        camera_file = st.camera_input('Kamerayla avuç içi fotoğrafı çek')
    selected = camera_file or palm_file
    if selected:
        palm_result = analyze_palm_image(selected, gates, profile)
        st.session_state['palm_result'] = palm_result
        st.image(selected, caption='Yüklenen/çekilen avuç içi görseli', width=360)
    else:
        palm_result = st.session_state.get('palm_result', palm_result)
    st.markdown(f"<div class='card'>{palm_result.get('summary','')}</div>", unsafe_allow_html=True)
    if palm_result.get('details'):
        for d in palm_result['details']:
            st.markdown(d)
    if palm_result.get('blind_spots_from_palm'):
        st.subheader('Avuç İçinden Bilinç Aynasına Aktarılan Kör Noktalar')
        for i, item in enumerate(palm_result['blind_spots_from_palm'], start=1):
            st.markdown(f"<div class='card'><b>Kör nokta izi {i}:</b> {item}</div>", unsafe_allow_html=True)
    st.markdown(validation_block('Avuç İçi Analizi', ['Görsel çizgi yoğunluğu', 'Kontrast', 'Sümer Kapılarıyla çapraz yorum', 'Kör nokta izleri'], palm_result.get('trust','Düşük/Orta')))

with tabs[6]:
    st.header('Göksel Rezonans')
    st.write('Dolunay, yeniay ve önemli Ay-Güneş pencereleri kişisel kapılarla birlikte yorumlanır.')
    if events:
        for e in events:
            st.markdown(f"<div class='card'><b>{e['Tarih']} — {e['Olay']}</b><br>Tema: {e['Tema']}<br>Telkin: {e['Dikkat']}</div>", unsafe_allow_html=True)
    else:
        st.warning('Göksel olay takvimi üretilemedi.')
    st.markdown(validation_block('Göksel Rezonans', ['Swiss Ephemeris Ay-Güneş konumu', 'Sümer Kapıları', 'Dönemsel yorum kuralları'], 'Orta'))

with tabs[7]:
    st.header('Yaşam Döngüleri')
    for c in cycles:
        st.markdown(f"<div class='card'><span class='gold'>{c['Başlık']}</span><br><b>Dönem:</b> {c['Dönem']}<br>{c['Yorum']}</div>", unsafe_allow_html=True)
    st.markdown(validation_block('Yaşam Döngüleri', ['Doğum kökü', 'Sümer kapıları', 'Dönemsel potansiyel modeli'], 'Orta'))

with tabs[8]:
    st.header('Karar Rehberi')
    question = st.text_area('Sorunuzu yazın', placeholder='Örn: Bu ortaklık bana uygun mu? Bu ilişkiye devam etmeli miyim? İş değiştirmeli miyim?')
    st.markdown(answer_question(question, gates, profile, cycles))
    st.markdown(validation_block('Karar Rehberi', ['Soru türü', 'Ana Kapı', 'Gölge Kapı', 'Karakter refleksi', 'Yaşam döngüsü'], 'Orta'))

with tabs[9]:
    st.header('Olasılık Yolları')
    st.markdown(f"""
<div class='card'><span class='gold'>Yol A — Güvenli ve Planlı İlerleme</span><br>Bu yol, {gates['destek']['name']} desteğiyle daha kontrollü ilerlemeyi temsil eder. Avantajı hata riskini azaltmasıdır; riski ise fırsatları yavaşlatmasıdır.</div>
<div class='card'><span class='gold'>Yol B — Hızlı Hamle ve Risk Alma</span><br>Bu yol, {gates['ana']['name']} enerjisinin görünür hareketidir. Avantajı cesaret ve sonuç üretme; riski gölge kapı tetiklendiğinde acele karar vermektir.</div>
<div class='card'><span class='gold'>Yol C — Bekle, Gözlemle, Yeniden Değerlendir</span><br>Bu yol, özellikle dolunay/retro/dikkat dönemlerinde faydalıdır. Avantajı netlik kazandırmasıdır; riski erteleme alışkanlığına dönüşmesidir.</div>
""", unsafe_allow_html=True)
    st.markdown(validation_block('Olasılık Yolları', ['Karakter analizi', 'Gölge Kapı', 'Göksel Rezonans', 'Yaşam Döngüleri'], 'Orta'))

with tabs[10]:
    st.header('Tam Tekâmül Raporu')
    # Avuç içi yüklenmişse raporu güncellemek için burada tekrar analiz edilir.
    report_palm = palm_result
    report_mirror = consciousness_mirror(gates, report_palm)
    report = full_report(name, personal, gates, profile, report_mirror, report_palm, events, cycles)
    st.markdown(report)
    st.download_button('Raporu TXT indir', report.encode('utf-8'), file_name=f'{name.replace(" ", "_")}_sumer_tekamul_raporu.txt', mime='text/plain')
