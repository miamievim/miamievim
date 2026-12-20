# -*- coding: utf-8 -*-
"""Haftalık rehber sayfaları (21 Aralık 2026 haftası): 2026 Miami konut piyasası (8 mahalle); Miami'ye taşınma maliyeti (ilk 90 gün).

Şablon: rehberler/index.html. Mahalle rakamları tools/reports/*.json dosyalarından okunur; diğer rakamlar kaynağıyla burada tutulur.
Kullanım: python3 tools/build_guides_2026_12_21.py
"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
BASE = 'https://miamievim.com'
DATE_ISO, DATE = '2026-12-21', '21 Aralık 2026'
NOTE_MARKET = 'Bu sayfa genel bilgilendirme amaçlıdır; yatırım, vergi, hukuk veya finansman tavsiyesi değildir ve gelecekteki fiyatlara ilişkin bir tahmin içermez. Medyan değerler tek bir mülkün değerini göstermez. Rakamlar üçüncü taraf kaynaklardan alınmıştır, garanti edilmez ve sonradan düzeltilebilir.'
NOTE_MOVE = 'Bu sayfa genel bilgilendirme amaçlıdır; hukuk, vergi, göçmenlik, sigorta veya finansman tavsiyesi değildir. Örnek bütçe bir teklif değildir; gerçek tutarlar binaya, kira sözleşmesine ve kişisel duruma göre değişir. Kira sözleşmesi için bir Florida avukatına, göçmenlik durumunuz için bir göçmenlik avukatına başvurun.'


def link(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{E(t)}</a>'


def hood(i, name):
    return f'<a href="/mahalle-raporlari/{i}/">{E(name)}</a>'


def rep(i):
    return json.load(open(os.path.join(ROOT, 'tools', 'reports', i + '.json'), encoding='utf-8'))


def usd(n, dec=0):
    s = f'{n:,.{dec}f}'
    return '$' + s.replace(',', '_').replace('.', ',').replace('_', '.')


def row(r, label):
    return next((v for k, v in r['rows'] if k.startswith(label)), '')


def rent(i, label):
    return int(re.sub(r'\D', '', row(rep(i)['rent'], label)))


def table(title, heads, rows, note):
    th = ''.join(f'<th>{E(h)}</th>' for h in heads)
    tb = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'''
  <section class="section bone">
    <div class="wrap">
      <div class="section-head"><div class="stack"><p class="eyebrow">Karşılaştırma</p><h2>{title}</h2></div></div>
      <div class="tbl"><table>
<thead><tr>{th}</tr></thead>
<tbody>{tb}</tbody></table></div>
      <p class="wm-note">{note}</p>
    </div>
  </section>'''


S = {
    'mr': ('MIAMI REALTORS®: Miami Condo Sales Rise as Ultra-Luxury Market Breaks Annual Records (Kasım 2026 verisi, 15 Aralık 2026)', 'https://www.miamirealtors.com/2026/12/15/miami-condo-sales-rise-as-ultra-luxury-market-breaks-annual-records/'),
    'wpj': ('World Property Journal: Miami\'s Ultra-Luxury Housing Market Breaks Annual Sales Records in 2026 (Aralık 2026)', 'https://www.worldpropertyjournal.com/real-estate-news/united-states/miami-beach/miami-2026-luxury-home-sales-data-miami-realtors-2026-housing-data-alfredo-pujol-miami-home-sales-data-december-2026-miami-2026-condo-sales-data-14916.php'),
    'fs8349': ('Florida Statutes 83.49: Deposit money or advance rent (2026 sürümü)', 'https://m.flsenate.gov/Statutes/83.49'),
    'fs83491': ('Florida Statutes 83.491: Fee in lieu of security deposit (2026 sürümü)', 'https://www.flsenate.gov/Laws/Statutes/2026/83.491'),
    'fs718112': ('Florida Statutes 718.112(2)(k): Kondominyum onay ücreti ve depozitosu (2026 sürümü)', 'https://www.flsenate.gov/Laws/Statutes/2026/718.112'),
    'cbb': ('CondoBlackBook: Questions to Ask When Renting a Condo (30 Eylül 2026)', 'https://www.condoblackbook.com/blog/questions-to-ask-when-renting-a-condo'),
    'lem': ('Lemonade: Moving to Miami, FL, A Renter\'s Real Guide (15 Aralık 2026)', 'https://www.lemonade.com/renters/explained/moving-to-miami-fl/'),
    'aa': ('ApartmentAdvisor: Guide to Finding an Apartment in the US as an International Renter (2 Kasım 2023)', 'https://apartmentadvisor.com/blog/post/guide-to-finding-an-apartment-in-the-us-as-an-international-renter'),
    'fpld': ('Florida Power & Light: Residential Deposits (Aralık 2026 erişimi)', 'https://www.fpl.com/rates/residential-deposits.html'),
    'fplb': ('ClickOrlando: New FPL rates take effect next month (14 Aralık 2026)', 'https://www.clickorlando.com/news/florida/2026/12/14/new-fpl-rates-take-effect-next-month-heres-how-high-theyll-go/'),
    'newres': ('FLHSMV: New Resident (Aralık 2026 erişimi)', 'https://flhsmv.gov/new-resident'),
    'visit': ('FLHSMV: Visiting Florida FAQs (Aralık 2026 erişimi)', 'https://flhsmv.gov/driver-licenses-id-cards/visiting-florida-faqs'),
    'nonimm': ('FLHSMV: What to Bring, Non-Immigrant (Aralık 2026 erişimi)', 'https://www.flhsmv.gov/driver-licenses-id-cards/what-to-bring/non-immigrant/'),
    'fees': ('FLHSMV: Fees (Aralık 2026 erişimi)', 'https://www.flhsmv.gov/fees'),
    'ins': ('FLHSMV: Florida Insurance Requirements (Aralık 2026 erişimi)', 'https://flhsmv.gov/insurance/'),
    'insq': ('Insure.com: Cheap car insurance in Miami, 2026 rates (12 Mart 2026)', 'https://www.insure.com/car-insurance/best-cheap-car-insurance-in-miami-fl/'),
    'fare': ('Miami-Dade County: Transit fare changes effective Feb. 1, 2027 (Aralık 2026 erişimi)', 'https://www.miamidade.gov/global/transportation/fare-increase.page'),
}


def zsrc(i, name):
    r = rep(i)['rent']['src']
    return (f'Zillow Rental Market Trends: {name} (26 Ekim 2026)', re.search(r'href="([^"]+)"', r).group(1))


def rsrc(i, name):
    r = rep(i)['sales']['src']
    return (f'Redfin: {name} Housing Market (28 Ekim 2026 erişimi)', re.search(r'href="([^"]+)"', r).group(1))


HOODS = [('brickell', 'Brickell'), ('downtown-miami', 'Downtown Miami'), ('edgewater', 'Edgewater'), ('coconut-grove', 'Coconut Grove'),
         ('coral-gables', 'Coral Gables'), ('doral', 'Doral'), ('aventura', 'Aventura'), ('sunny-isles', 'Sunny Isles Beach')]


# ---------------------------------------------------------------- Rehber 1: 2026 konut piyasası, 8 mahalle
def build_market():
    cs = {k: S[k] for k in ('mr', 'wpj')}
    for i, n in HOODS:
        cs['r_' + i] = rsrc(i, n)
    for i, n in HOODS:
        cs['z_' + i] = zsrc(i, n)
    stats = [
        ('$397.490', 'Miami-Dade kondominyum medyan satış fiyatı', 'Kasım 2026; bir yıl önceye göre +%0,63. Kaynak: ' + link(S['mr'][1], 'MIAMI REALTORS®') + '.'),
        ('$700.000', 'Miami-Dade müstakil ev medyan satış fiyatı', 'Kasım 2026; bir yıl önceye göre +%4,3. Kaynak: ' + link(S['mr'][1], 'MIAMI REALTORS®') + '.'),
        ('13,1 ay', 'Satıştaki kondominyum stoku', 'Kasım 2026; müstakil evlerde aynı gösterge 5,5 ay. Kaynak: ' + link(S['mr'][1], 'MIAMI REALTORS®') + '.'),
    ]
    rows = []
    for i, n in HOODS:
        s, r = rep(i)['sales'], rep(i)['rent']
        med, chg = re.match(r'(.*?) <small>\((?:yıllık )?(.*?)\)</small>', row(s, 'Medyan satış fiyatı')).groups()
        days = row(s, 'Medyan satış süresi')
        p = re.match(r'(.*?) / ft².*?<small>\((?:yıllık )?(.*?)\)</small>', row(s, 'Fit kare fiyatı'))
        rows.append([hood(i, n), med.replace('yaklaşık ', '≈ '), chg, p.group(1).replace('yaklaşık ', '≈ ') + f'<br><small>{p.group(2)}</small>', days.replace(' <small>', '<br><small>'), usd(r['avg'])])
    extra = table('8 mahalle, <em>yan yana</em>', ['Mahalle', 'Medyan satış', 'Yıllık değişim', 'Fiyat / ft²', 'Medyan satış süresi', 'Ortalama kira (aylık)'], rows,
                  'Satış rakamları: Redfin, 28 Ekim 2026 erişimi (son 3 aylık dönem; "≈" işaretli satırlarda Redfin yuvarlanmış değer yayımlıyor). Kira: Zillow, 26 Ekim 2026; Brickell, Downtown Miami, Edgewater ve Coconut Grove için ilgili posta kodunun ortalaması. Mahalle verileri Kasım 2026 ilçe verilerinden daha eski bir dönemi gösterir; ikisini doğrudan karşılaştırmayın.')
    sections = [
        ('01', 'Kısa cevap', [
            '2026\'nın sonunda Miami\'de tek bir konut piyasası yok. Kasım 2026\'da Miami-Dade\'de müstakil ev medyanı bir yılda %4,3 artarak $700.000 oldu; kondominyum medyanı ise %0,63 artışla $397.490\'da neredeyse yerinde kaldı.',
            'Asıl fark stokta: satıştaki kondominyumlar mevcut satış hızıyla 13,1 ayda, müstakil evler 5,5 ayda tükenir. Kaynağa göre dengeli piyasa 6 ila 9 ay arasıdır; yani kondominyumda alıcının, müstakil evde satıcının eli daha güçlüdür.',
            'Mahalle düzeyinde de yön aynı değil: Coconut Grove ve Coral Gables\'ta medyan ve fit kare fiyatı birlikte yükselirken, Sunny Isles Beach, Aventura ve Edgewater\'da ikisi birlikte geriledi (Redfin, Ekim 2026 erişimi).',
        ], ['mr', 'wpj']),
        ('02', 'İlçe geneli: Kasım 2026', [
            '<strong>Satış adedi:</strong> Kondominyum satışları yıllık %3 artarak 788\'e çıktı; müstakil ev satışları %11,9 azalarak 664\'e indi. Toplam 1.452 satış, bir yıl öncesinin %4,3 altında.',
            '<strong>Satıştaki ilanlar:</strong> Toplam 17.198 aktif ilan var (yıllık −%5,9): 12.370 kondominyum ve 4.828 müstakil ev.',
            '<strong>Süre:</strong> İlandan kapanışa medyan süre kondominyumda 106 gün, müstakil evde 85 gün.',
            '<strong>Nakit alım:</strong> Satışların %37,3\'ü nakit kapandı; oran kondominyumda %46,8, müstakil evde %25,9.',
            '<strong>Kredi maliyeti:</strong> 30 yıllık sabit faizli konut kredisinin ortalama faizi 10 Aralık 2026 itibarıyla %7,23; bir yıl önce %6,22 idi (Freddie Mac verisi, MIAMI REALTORS® aktarımı). Yabancı alıcılara verilen kredilerin şartları bu ortalamadan farklıdır.',
        ], ['mr']),
        ('03', 'Fiyatı yükselen mahalleler', [
            hood('coconut-grove', 'Coconut Grove') + ': Medyan yaklaşık $1.890.000 (+%9,3), fit kare fiyatı yaklaşık $1.100 (+%20,9).',
            hood('coral-gables', 'Coral Gables') + ': Medyan $1.399.334 (+%7,6), fit kare fiyatı $819 (+%16,4). Medyan satış süresi 87 gün ile tablodaki en kısa süre.',
            hood('brickell', 'Brickell') + ': Medyan yaklaşık $660.000 (+%18,4), ancak fit kare fiyatı %4,8 geriledi. Bu ikili, fiyatların genel olarak arttığını değil, son dönemde daha büyük veya farklı tipte dairelerin satıldığını düşündürür.',
            'İlk iki mahallede müstakil ev stoku belirgindir; ilçe genelinde müstakil ev ile kondominyum arasında görülen ayrışma burada da izlenir.',
        ], ['r_coconut-grove', 'r_coral-gables', 'r_brickell']),
        ('04', 'Yatay seyreden ve gerileyen mahalleler', [
            hood('doral', 'Doral') + ' ve ' + hood('downtown-miami', 'Downtown Miami') + ': Medyan bir yıl önceyle hemen hemen aynı (+%0,7 ve +%0,4). Downtown\'da satış süresi 135 günden 153 güne uzadı.',
            hood('aventura', 'Aventura') + ': Medyan $456.782 (−%3,8), fit kare fiyatı $333 (−%8,1). Buna karşılık satış adedi 186\'dan 214\'e çıktı, satış süresi 165 günden 137 güne indi.',
            hood('sunny-isles', 'Sunny Isles Beach') + ': Medyan $644.693 (−%7,6), fit kare fiyatı $438 (−%12,4); 176 gün ile tablodaki en uzun satış süresi.',
            hood('edgewater', 'Edgewater') + ': Medyan yaklaşık $526.000 (−%37,4). Bu oran yalnızca 24 satışa dayanıyor; az sayıda satışta birkaç büyük daire medyanı sert biçimde oynatabilir. Fit kare fiyatındaki −%22,3 da aynı ihtiyatla okunmalıdır.',
        ], ['r_doral', 'r_downtown-miami', 'r_aventura', 'r_sunny-isles', 'r_edgewater']),
        ('05', 'Pazarlık payı ne kadar?', [
            'Redfin\'in Ekim 2026\'da erişilen verilerine göre satışlar ilan fiyatının ortalama olarak şu kadar altında kapandı: Sunny Isles Beach %7,2, Aventura %6,9, Coconut Grove %6,2, Downtown Miami %5,7, Brickell %5,5, Coral Gables %5,2, Edgewater %5,0 ve Doral %3,5.',
            'İlçe genelinde Kasım 2026\'da satıcılar ilk ilan fiyatlarının kondominyumda %93\'ünü, müstakil evde %95\'ini aldı (medyan, MIAMI REALTORS®).',
            'Bunlar ortalamadır, bir dairede ne kadar indirim alınacağını göstermez. Teklif öncesinde aynı binadaki son satışlara, dairenin ilanda kaldığı süreye ve önceki fiyat indirimlerine bakın. Kondominyumda düşük fiyatın arkasında yüksek aidat veya yaklaşan bir özel aidat (special assessment) olup olmadığını da mutlaka kontrol edin.',
        ], ['mr', 'r_sunny-isles', 'r_aventura']),
        ('06', 'Kiralar ne yönde?', [
            'Zillow\'un 26 Ekim 2026 verisinde ortalama ilan kirası bir yılda Downtown Miami\'de $461, Coconut Grove\'da $400 ve Coral Gables\'ta $250 arttı. Edgewater\'da $346, Doral\'da $90 ve Brickell\'de $50 geriledi; Aventura ve Sunny Isles Beach\'te değişmedi.',
            'Ortalama kirayı medyan satış fiyatına bölerek getiri hesaplamak yanıltıcıdır: iki rakam farklı büyüklükte konutlardan oluşur. Doğru hesap, tek bir dairenin kirasından aidat, emlak vergisi, sigorta ve boş kalma payı düşülerek yapılır; <a href="/yatirim/">net getiri hesaplayıcısı</a> bu kalemleri tek tek sorar.',
        ], ['z_downtown-miami', 'z_coconut-grove', 'z_coral-gables', 'z_edgewater', 'z_doral', 'z_brickell']),
        ('07', 'Bu rakamlar nasıl okunmalı?', [
            '<strong>Alıcıysanız:</strong> Kondominyumda seçenek çok ve satış süreleri uzun; karşılaştırma yapmak ve belgeleri incelemek için zamanınız var. Müstakil evde stok daha dar, hazırlıklı olmak daha önemli.',
            '<strong>Satıcıysanız:</strong> Kondominyumda ilk ilan fiyatı belirleyici; ilçe genelinde ilandan kapanışa medyan 106 gün sürüyor.',
            '<strong>Medyanı tek başına kullanmayın:</strong> Medyan, satılan konutların karışımına bağlıdır. Fit kare fiyatı, satış adedi ve satış süresiyle birlikte okuyun.',
            'Her mahallenin vergi oranı, aidat, sigorta ve sel bölgesi bilgisi <a href="/mahalle-raporlari/">mahalle raporlarında</a>; yapım aşamasındaki binalar <a href="/yeni-projeler/">yeni projeler sayfasında</a>.',
        ], []),
    ]
    faq = [
        ('Miami\'de ev fiyatları 2026\'da düştü mü?', 'İlçe genelinde düşmedi: Kasım 2026\'da Miami-Dade\'de müstakil ev medyanı yıllık %4,3 artışla $700.000, kondominyum medyanı %0,63 artışla $397.490 oldu (MIAMI REALTORS®). Bazı mahallelerde ise geriledi; Redfin\'in Ekim 2026\'da erişilen verisinde Sunny Isles Beach medyanı %7,6, Aventura medyanı %3,8 aşağıda.'),
        ('Miami\'de şu an alıcı piyasası mı, satıcı piyasası mı?', 'Konut tipine göre değişir. Kasım 2026\'da kondominyumda 13,1 aylık, müstakil evde 5,5 aylık stok vardı. 6 ila 9 ay dengeli kabul edildiğinde kondominyum alıcı, müstakil ev satıcı lehinedir (MIAMI REALTORS® ve World Property Journal).'),
        ('Brickell\'de medyan daire fiyatı ne kadar?', 'Redfin\'in 28 Ekim 2026\'da erişilen verisine göre Brickell\'de medyan konut satış fiyatı yaklaşık $660.000, fit kare fiyatı $585. Medyan satış süresi 146 gün; satışlar ilan fiyatının ortalama %5,5 altında kapanıyor.'),
        ('Miami\'de evler ilan fiyatının ne kadar altında satılıyor?', 'Bu rehberdeki sekiz mahallede ortalama fark %3,5 (Doral) ile %7,2 (Sunny Isles Beach) arasında (Redfin, 28 Ekim 2026 erişimi). Bu bir ortalamadır; tek bir konutta sonuç binaya, duruma ve ilanda kalma süresine göre değişir.'),
        ('2027\'de Miami\'de fiyatlar ne olur?', 'Bu rehber fiyat tahmini yapmaz. İzlenebilecek göstergeler; aylık stok süresi, satış adedi, konut kredisi faizi ve fit kare fiyatıdır. Bu bilgi yatırım tavsiyesi değildir.'),
    ]
    return dict(
        slug='miami-konut-piyasasi-2026', url=BASE + '/rehberler/miami-konut-piyasasi-2026/', cs=cs,
        title='2026 Miami Konut Piyasası: 8 Mahallede Fiyat ve Kira | Aleyna Bozoklar',
        desc='Miami\'de ev fiyatları 2026\'da ne yaptı? Kasım 2026 ilçe verileri ve 8 mahallede medyan fiyat, satış süresi, pazarlık payı ve kira; kaynaklı ve tarihli.',
        og='2026 Miami konut piyasası: 8 mahallenin karşılaştırması', headline='2026 Miami konut piyasası: 8 mahallede fiyat, satış süresi, pazarlık payı ve kira',
        crumb='2026 konut piyasası', tab='2026 konut piyasası',
        h1='<span class="ent">2026 <span lang="en">Miami</span> konut piyasası: </span><em>8 mahalle</em>',
        lead='Fiyatlar nerede yükseldi, nerede geriledi, evler kaç günde satılıyor ve ne kadar pazarlık payı var? Kasım 2026 ilçe verileri ve sekiz mahallenin karşılaştırması.',
        date_iso=DATE_ISO, date=DATE, stats=stats, sections=sections, faq=faq, extra=extra,
        sources=list(cs.values()), cta=('/mahalle-raporlari/', 'Mahalle raporlarını inceleyin'), css=['report'], note=NOTE_MARKET)


# ---------------------------------------------------------------- Rehber 2: taşınma maliyeti, ilk 90 gün
def build_move():
    hs = ['brickell', 'edgewater', 'sunny-isles', 'doral', 'aventura', 'coral-gables']
    names = dict(HOODS)
    cs = {k: S[k] for k in ('cbb', 'lem', 'aa', 'fs8349', 'fs83491', 'fs718112', 'fpld', 'fplb', 'newres', 'visit', 'nonimm', 'fees', 'ins', 'insq', 'fare')}
    for i in hs:
        cs['z_' + i] = zsrc(i, names[i])
    R = {i: rent(i, '1 yatak') for i in hs}
    rows = [[hood(i, names[i]), usd(R[i]), usd(3 * R[i]), usd(5 * R[i])] for i in hs]
    extra = table('1 yatak odalı dairede <em>kira bütçesi</em>', ['Mahalle', 'Ortalama kira (aylık)', 'Girişte (ilk ay + son ay + 1 aylık depozito)', 'İlk 90 günde toplam'], rows,
                  'Kira: Zillow Rental Market Trends, 1 yatak odalı ilan ortalaması, 26 Ekim 2026 (Brickell için 33131, Edgewater için 33137 posta kodu). İlk 90 gün: girişteki üç aylık tutar ile ikinci ve üçüncü ayın kirası. Depozito ve son ay kirası harcanmış değil, önceden bağlanmış paradır. Bina ücretleri dahil değildir.')
    b = R['brickell']
    el = 141.87
    dmv = 48 + 225 + 28 + 85.25 + 22.5
    common = 5 * b + 150 + 3 * el + 2 * el
    car = common + 3 * 389 + dmv
    nocar = common + 3 * 137.25
    stats = [
        ('3 kira', 'Anahtar teslimindeki yaygın peşin ödeme', 'İlk ay, son ay ve bir aylık depozito. Florida yasası depozitoya üst sınır koymaz; tutar sözleşmeyle belirlenir. Kaynak: ' + link(S['cbb'][1], 'CondoBlackBook') + ' (Eylül 2026), ' + link(S['fs8349'][1], 'Fla. Stat. 83.49') + '.'),
        ('$389', 'Miami\'de tam kapsamlı araç sigortası (aylık ortalama)', '40 yaşında, temiz sicilli ve iyi sigorta puanlı örnek sürücü için; yıllık $4.672. ABD\'de geçmişi olmayan sürücüde prim farklı olur. Kaynak: ' + link(S['insq'][1], 'Insure.com') + ' (Mart 2026).'),
        ('30 gün', 'Florida ehliyeti için süre', 'Florida\'da yerleşik sayıldıktan sonra araç kullanmak için Florida ehliyeti alma süresi. Kaynak: ' + link(S['newres'][1], 'FLHSMV') + ' (Aralık 2026 erişimi).'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            f'Miami\'ye taşınırken ilk 90 günün en büyük kalemi kiradır ve büyük kısmı ilk gün ödenir. Brickell\'de ortalama kirası {usd(b)} olan 1 yatak odalı bir dairede anahtar teslimi yaklaşık {usd(3*b)}, ilk 90 gün toplam {usd(5*b)} kira ve depozito gerektirir (Zillow, 26 Ekim 2026 kira verisiyle hesaplandı).',
            f'Başvuru ücreti, elektrik ve ulaşım eklendiğinde aşağıdaki örnek bütçe araçsız yaklaşık {usd(round(nocar,-2))}, araçla yaklaşık {usd(round(car,-2))} olur. Araç bedeli, eşya, sağlık sigortası, gıda, uçak bileti ve nakliye bu tutarın dışındadır.',
            'Aynı hesap ' + hood('doral', 'Doral') + ', ' + hood('aventura', 'Aventura') + ' veya ' + hood('coral-gables', 'Coral Gables') + f'\'ta 1 yatak odalı bir daire için daha düşük çıkar; örneğin Aventura\'da girişte {usd(3*R["aventura"])}, 90 günde {usd(5*R["aventura"])}.',
        ], ['z_brickell', 'z_aventura']),
        ('02', 'Anahtar tesliminde ne ödenir?', [
            '<strong>İlk ay, son ay ve depozito:</strong> Kondominyum kiralamalarında yaygın uygulama ilk ayın kirası, son ayın kirası ve bir aylık depozitodur. Kiralık stoku yüksek bölgelerde bazı mal sahipleri depozitoyu azaltabilir; pazarlık konusu yapılabilir.',
            '<strong>Başvuru ve kredi kontrolü:</strong> Başvuru başına genellikle $50–150 arasıdır ve çoğunlukla iade edilmez.',
            '<strong>Kondominyum derneği onayı:</strong> Birçok binada taşınmadan önce derneğin onayı gerekir. Dernek, yalnızca bina belgeleri onay ve ücret öngörüyorsa ücret alabilir; yasadaki tavan başvuran başına $150\'dir, eşler tek başvuran sayılır ve tavan beş yılda bir enflasyona göre güncellenir (güncel tutarı Florida DBPR yayımlar). Belgeler izin veriyorsa dernek, ortak alanlar için bir aylık kiraya kadar ayrıca depozito isteyebilir.',
            '<strong>Taşınma günü:</strong> Bazı binalar $500–1.000 arası iade edilebilir asansör depozitosu ister; birçok bina nakliyeciden sigorta belgesi (certificate of insurance) talep eder. Bu şartları sözleşmeden önce yazılı isteyin.',
        ], ['cbb', 'lem', 'fs718112']),
        ('03', 'ABD\'de kredi geçmişiniz yoksa', [
            'Mal sahipleri genellikle aylık kiranın 2,5–3 katı belgelenebilir gelir arar ve kredi raporuna bakar. Türkiye\'den yeni gelen birinin ABD\'de kredi geçmişi çoğunlukla olmadığı için dosyayı başka belgelerle güçlendirmek gerekir.',
            '<strong>Hazırlanacak belgeler:</strong> Pasaport, göçmenlik durumunu gösteren belge, iş teklifi veya gelir yazısı (öğrenciyseniz kabul mektubu), kirayı karşıladığınızı gösteren banka hesap özetleri ve önceki kiralamalardan referans. Türkçe belgelerin İngilizce çevirisini baştan hazırlamak süreci hızlandırır.',
            '<strong>Seçenekler:</strong> ABD\'de yaşayan bir kefil veya ücretli kefalet hizmeti. Daha yüksek depozito ya da birkaç aylık peşin kira isteniyorsa tutarın hangi hesapta tutulacağı ve nasıl iade edileceği sözleşmede yazmalıdır.',
            '<strong>Dolandırıcılığa karşı:</strong> Daireyi görmeden (en azından canlı görüntülü turla) ve mal sahibinin kimliğini ilçe tapu kayıtlarından doğrulamadan para göndermeyin.',
        ], ['lem', 'aa']),
        ('04', 'Depozitonuzu yasa nasıl korur?', [
            'Fla. Stat. 83.49\'a göre mal sahibi depozitoyu Florida\'daki bir bankada ayrı bir hesapta tutmak (veya teminat senedi vermek) zorundadır; kendi parasıyla karıştıramaz. Beş veya daha fazla konut kiralayan mal sahipleri, paranın nerede tutulduğunu 30 gün içinde yazılı bildirir.',
            '<strong>Çıkışta:</strong> Kesinti yapılmayacaksa depozito 15 gün içinde iade edilir. Kesinti yapılacaksa mal sahibi 30 gün içinde gerekçesini yazılı bildirir; kiracının itiraz için 15 günü vardır. Girişte tarihli fotoğraf ve video çekmek en iyi kanıttır.',
            '<strong>Depozito yerine ücret:</strong> Bazı mal sahipleri depozito yerine bir ücret önerebilir (Fla. Stat. 83.491). Bu ücret depozito değildir, iade edilmeyebilir ve sizi hasar veya kira borcundan korumaz. Dilediğiniz zaman depozito ödeyerek bu düzenden çıkabilirsiniz.',
        ], ['fs8349', 'fs83491']),
        ('05', 'Elektrik ve diğer abonelikler', [
            '<strong>Fatura:</strong> Florida Power & Light (FPL), ayda 1.000 kWh kullanan tipik bir konut faturasının 1 Ocak 2027\'de $136,64\'ten $141,87\'ye çıkacağını öngörüyor. Klima kullanımı, dairenin büyüklüğü ve yalıtımı tutarı değiştirir.',
            '<strong>Depozito:</strong> FPL, kredi puanına bakarak depozito isteyebilir; tutar o adreste beklenen iki aylık kullanıma göre belirlenir. Yukarıdaki tipik faturayla bu yaklaşık $284 eder. Depozito koşullar sağlandığında 23 ay kesintisiz abonelik sonunda faiziyle iade edilir.',
            'Su, çöp, internet ve televizyon bazı kondominyumlarda aidata, dolayısıyla kiraya dahildir. Neyin dahil olduğunu sözleşmede satır satır görün.',
        ], ['fplb', 'fpld']),
        ('06', 'Ulaşım: araçlı ve araçsız', [
            '<strong>Ehliyet:</strong> Geçerli Türk ehliyetiyle ziyaretçi olarak araç kullanabilirsiniz. Florida\'da işe başlamak, çocuğunuzu devlet okuluna kaydettirmek veya altı aydan uzun yaşamak gibi durumlarda yerleşik sayılırsınız ve 30 gün içinde Florida ehliyeti almanız gerekir. Göçmen olmayan statüde başvuranlar statü belgesi, sosyal güvenlik numarası belgesi ve iki adres belgesi götürür.',
            '<strong>Araç kaydı:</strong> Yerleşik olduktan sonra 10 gün içinde Florida\'da yetkili bir acenteden sigorta yaptırmanız gerekir. Zorunlu asgari teminat $10.000 PIP ve $10.000 maddi hasardır (PDL); bu tutarlar ciddi bir kazada yetersiz kalabilir.',
            '<strong>Devlet ücretleri:</strong> Ehliyet $48, ilk kayıt ücreti $225, plaka $28, ikinci el araç için tapu (title) $85,25 ve araç ağırlığına göre $14,50–32,50 temel yıllık vergi. Vergi ofisi işlem ücretleri ve satış vergisi ayrıca eklenir.',
            '<strong>Toplu taşıma:</strong> Metromover ücretsizdir. Metrobus ve Metrorail aylık kartı 31 Ocak 2027\'ye kadar $112,50; 1 Şubat 2027\'den itibaren $137,25. Tek biniş $2,25\'ten $2,75\'e çıkıyor. ' + hood('brickell', 'Brickell') + ' ve ' + hood('downtown-miami', 'Downtown Miami') + ' araçsız yaşamın en kolay olduğu bölgelerdir.',
        ], ['newres', 'visit', 'nonimm', 'ins', 'fees', 'fare']),
        ('07', 'Örnek bütçe: Brickell, 1 yatak odalı, ilk 90 gün', [
            f'<strong>Kira ve depozito:</strong> {usd(b)} × 5 (ilk üç ay, son ay, depozito) = {usd(5*b)}.',
            f'<strong>Başvuru veya dernek onayı:</strong> $150 (tek başvuru varsayımı).',
            f'<strong>Elektrik:</strong> Üç fatura {usd(3*el,2)} ve olası depozito {usd(2*el,2)}.',
            f'<strong>Araçsız:</strong> Üç aylık toplu taşıma kartı {usd(3*137.25,2)} (Şubat 2027 tarifesi). Toplam: <strong>{usd(nocar,2)}</strong>.',
            f'<strong>Araçla:</strong> Üç aylık sigorta {usd(3*389)} ve ehliyet, kayıt, plaka ile tapu ücretleri {usd(dmv,2)} (ikinci el, 2.500–3.499 libre araç; işlem ücretleri hariç). Toplam: <strong>{usd(car,2)}</strong>.',
            'Dahil olmayanlar: araç bedeli, otopark, eşya, sağlık sigortası, gıda, telefon, uçak bileti ve nakliye. Beklenmedik giderler için ayrıca bir pay ayırın.',
        ], ['z_brickell', 'fplb', 'fpld', 'insq', 'fees', 'fare']),
        ('08', '90 günlük takvim', [
            '<strong>Gelmeden önce:</strong> Belgeleri ve çevirileri hazırlayın, bütçenize uyan mahalleleri daraltın (<a href="/mahalle-testi/">mahalle testi</a> yardımcı olur), görüntülü turları planlayın.',
            '<strong>1.–2. hafta:</strong> Kısa süreli konaklamadan daireleri yerinde görün, başvuruyu yapın, dernek onayını bekleyin. Onay süresi binaya göre değişir; sözleşme başlangıcını buna göre seçin.',
            '<strong>3.–4. hafta:</strong> Sözleşme ve ödemeler, elektrik aboneliği, kiracı sigortası, banka hesabı. Yerleşik sayılıyorsanız ehliyet ve araç sigortası sürelerini takip edin.',
            '<strong>2.–3. ay:</strong> Günlük ulaşım sürenizi ve gerçek giderlerinizi ölçün. Satın almayı düşünüyorsanız bu dönem, bölgeyi farklı gün ve saatlerde tanımak için iyi bir fırsattır.',
            'Okul kaydı gerekiyorsa atama adrese göre yapılır; sözleşmeden önce adresi <a href="https://www.dadeschools.net/" target="_blank" rel="noopener">Miami-Dade County Public Schools</a> üzerinden kontrol edin.',
        ], []),
    ]
    faq = [
        ('Miami\'ye taşınmak için ilk etapta ne kadar para gerekir?', f'Brickell\'de ortalama kirası {usd(b)} olan 1 yatak odalı bir daire için ilk 90 günde kira, depozito, başvuru, elektrik ve ulaşım toplamı araçsız yaklaşık {usd(round(nocar,-2))}, araçla yaklaşık {usd(round(car,-2))} tutar (Ekim–Aralık 2026 verileriyle örnek hesap). Araç bedeli, eşya, sağlık sigortası, gıda ve uçuş dahil değildir.'),
        ('Miami\'de ev kiralarken kaç aylık peşin ödeme istenir?', 'Yaygın uygulama ilk ayın kirası, son ayın kirası ve bir aylık depozito, yani üç aylık kiradır (CondoBlackBook, Eylül 2026). Florida yasası depozitoya üst sınır koymaz; tutar sözleşmeyle belirlenir.'),
        ('Kredi geçmişi olmadan Miami\'de ev kiralanır mı?', 'Mümkündür, ancak daha güçlü bir dosya gerekir: pasaport, göçmenlik durumu belgesi, gelir veya iş yazısı, banka hesap özetleri ve mümkünse ABD\'de yaşayan bir kefil. Karar mal sahibine ve binanın kurallarına bağlıdır.'),
        ('Türk ehliyetiyle Florida\'da araç kullanılır mı?', 'Ziyaretçiler kendi ülkelerinin geçerli ehliyetiyle araç kullanabilir. Florida\'da yerleşik sayıldıktan sonra 30 gün içinde Florida ehliyeti almak gerekir (FLHSMV, Aralık 2026 erişimi).'),
        ('Miami\'de araçsız yaşanır mı?', 'Brickell ve Downtown Miami\'de mümkündür: Metromover ücretsizdir, Metrorail ve Metrobus aylık kartı 1 Şubat 2027\'den itibaren $137,25 olacaktır (Miami-Dade County). Diğer birçok bölgede günlük yaşam araca bağlıdır.'),
    ]
    return dict(
        slug='miami-tasinma-maliyeti', url=BASE + '/rehberler/miami-tasinma-maliyeti/', cs=cs,
        title='Miami\'ye Taşınma Maliyeti: İlk 90 Günün Bütçesi | Aleyna Bozoklar',
        desc='Miami\'ye taşınmak ne kadar tutar? Kira, depozito, dernek onayı, elektrik, ehliyet ve araç sigortasıyla ilk 90 günün kaynaklı örnek bütçesi.',
        og='Miami\'ye taşınma maliyeti: ilk 90 günün bütçesi', headline='Miami\'ye taşınma maliyeti: kira, depozito, abonelik ve ulaşımla ilk 90 günün bütçesi',
        crumb='Taşınma maliyeti', tab='Taşınma maliyeti',
        h1='<span class="ent"><span lang="en">Miami</span>\'ye taşınma maliyeti: </span><em>ilk 90 gün</em>',
        lead='Anahtar tesliminde kaç kira ödenir, kredi geçmişi olmadan nasıl kiralanır, elektrik, ehliyet ve araç sigortası ne tutar? Altı mahalle için kira tablosu ve örnek bütçe.',
        date_iso=DATE_ISO, date=DATE, stats=stats, sections=sections, faq=faq, extra=extra,
        sources=list(cs.values()), cta=('/mahalle-testi/', 'Mahalle testini çözün'), css=['report'], note=NOTE_MOVE)


GUIDES = [build_market, build_move]

# ---------------------------------------------------------------- ortak sayfa üretimi
TABS = [('/rehberler/', 'Tüm rehberler'), ('/rehberler/neden-miami/', 'Neden Miami?')]


def agent_node():
    """Ana sayfadaki RealEstateAgent düğümü, olduğu gibi (tek kaynak: index.html)."""
    t = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        d = json.loads(m)
        for n in d.get('@graph', [d]):
            if n.get('@id') == BASE + '/#aleyna':
                return n
    raise SystemExit('RealEstateAgent düğümü bulunamadı')


def render(g, tpl, tabs):
    head_end = tpl.index('</head>')
    body_start = tpl[tpl.index('<body>'):tpl.index('<main id="main">')]
    footer = tpl[tpl.index('</main>') + len('</main>'):]
    head = tpl[:tpl.index('<title>')]
    links = re.findall(r'<link (?:rel="(?:preconnect|stylesheet|icon|apple-touch-icon)"|href="https://fonts\.googleapis\.com)[^>]*>', tpl[:head_end])
    for c in g.get('css', []):
        links.append(f'<link rel="stylesheet" href="/assets/{c}.css">')
    srcs = g['sources']
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': g['headline'], 'description': g['desc'], 'inLanguage': 'tr', 'url': g['url'],
         'mainEntityOfPage': g['url'], 'dateModified': g['date_iso'], 'datePublished': g['date_iso'],
         'image': BASE + '/assets/og-image.png',
         'author': {'@id': BASE + '/#aleyna'},
         'publisher': {'@id': BASE + '/#aleyna'},
         'citation': [u for _, u in srcs]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Ana sayfa', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Rehberler', 'item': BASE + '/rehberler/'},
            {'@type': 'ListItem', 'position': 3, 'name': g['crumb'], 'item': g['url']}]},
        agent_node(),
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in g['faq']]},
    ]}
    meta = f'''<title>{E(g["title"])}</title>
<meta name="description" content="{E(g["desc"])}">
<link rel="canonical" href="{g["url"]}">
<meta property="og:type" content="article">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{E(g["og"])}">
<meta property="og:description" content="{E(g["desc"])}">
<meta property="og:url" content="{g["url"]}">
<meta property="og:image" content="{BASE}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0F0F0F">
{chr(10).join(links)}
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
'''
    path = '/rehberler/' + g['slug'] + '/'
    cur = ' aria-current="page"'
    tabnav = ''.join(f'<a href="{u}"{cur if u == path else ""}>{E(t)}</a>' for u, t in tabs)
    stats = ''.join(f'<div class="ruled"><span class="big">{E(b)}</span><h3>{E(h)}</h3><p>{p}</p></div>' for b, h, p in g['stats'])
    keys = {u: t for t, u in srcs}
    secs = ''
    for n, h, ps, sk in g['sections']:
        src = ''
        if sk:
            src = '<p class="wm-src">Kaynak: ' + ' · '.join(link(g['cs'][k][1], g['cs'][k][0]) for k in sk) + '</p>'
        secs += f'''
      <div class="wm-row">
        <div class="wm-h"><span class="wm-n">{n}</span><h2>{E(h)}</h2></div>
        <div class="wm-b">{"".join(f"<p>{p}</p>" for p in ps)}{src}</div>
      </div>'''
    faq = ''.join(f'<details class="faq-item"><summary>{E(q)}</summary><div class="a"><p>{E(a)}</p></div></details>' for q, a in g['faq'])
    srclist = ''.join(f'<li>{link(u, t)}</li>' for t, u in srcs)
    after = ''
    if g.get('after_sections'):
        after = f'''
  <section class="section white">
    <div class="wrap">
      {g["after_sections"]}
    </div>
  </section>'''
    main = f'''<main id="main">
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow"><a href="/rehberler/" style="color:inherit">Rehberler</a> · {E(g["crumb"])}</p>
      <h1>{g["h1"]}</h1>
      <p class="lead">{E(g["lead"])} Yayın: {g["date"]}.</p>
      <nav class="subtabs" aria-label="Rehberler alt menüsü">{tabnav}</nav>
    </div>
  </section>

  <section class="section white">
    <div class="wrap">
      <div class="grid-3 wm-stats">{stats}</div>
    </div>
  </section>
{g.get("extra", "")}
  <section class="section">
    <div class="wrap wm">{secs}
    </div>
  </section>
{after}
  <section class="section bone">
    <div class="wrap">
      <div class="section-head"><div class="stack"><p class="eyebrow">Sık sorulan sorular</p><h2>Kısa <em>cevaplar</em></h2></div></div>
      <div class="faq">{faq}</div>
      <div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:48px">
        <a class="btn" href="{g["cta"][0]}">{E(g["cta"][1])}</a>
        <a class="btn btn-line" href="/#iletisim">Tanışma görüşmesi planlayın</a>
      </div>
      <h3 class="wm-srch">Kaynaklar</h3>
      <ol class="wm-srcs">{srclist}</ol>
      <p class="wm-note">{E(g['note'])}</p>
    </div>
  </section>
</main>'''
    out = head + meta + body_start + main + footer
    d = os.path.join(ROOT, 'rehberler', g['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)




def main():
    tpl = open(os.path.join(ROOT, 'rehberler', 'index.html'), encoding='utf-8').read()
    guides = [b() for b in GUIDES]
    tabs = TABS + [('/rehberler/' + g['slug'] + '/', g['tab']) for g in guides]
    for g in guides:
        render(g, tpl, tabs)
        print('ok', g['slug'])
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'stamp_assets.py')], check=True)


if __name__ == '__main__':
    main()
