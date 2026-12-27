# -*- coding: utf-8 -*-
"""Haftalık rehber sayfaları (28 Aralık 2026 haftası): Miami-Dade, Broward ve Palm Beach karşılaştırması; yabancı olarak ev satmak (FIRPTA).

Şablon: rehberler/index.html. Bölge rakamları tools/reports/*.json dosyalarından okunur; diğer rakamlar kaynağıyla burada tutulur.
Kullanım: python3 tools/build_guides_2026_12_28.py
"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
BASE = 'https://miamievim.com'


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


DATE_ISO, DATE = '2026-12-28', '28 Aralık 2026'
NOTE_COUNTY = 'Bu sayfa genel bilgilendirme amaçlıdır; yatırım, vergi, hukuk veya finansman tavsiyesi değildir ve gelecekteki fiyatlara ilişkin bir tahmin içermez. Medyan değerler tek bir mülkün değerini göstermez. Rakamlar üçüncü taraf kaynaklardan alınmıştır, garanti edilmez ve sonradan düzeltilebilir. Okul ve suç verileri için resmi kaynaklara başvurun.'
NOTE_SELL = 'Bu sayfa genel bilgilendirme amaçlıdır; vergi, hukuk veya finansman tavsiyesi değildir. FIRPTA, ABD gelir vergisi ve Türkiye\'deki beyan yükümlülükleri kişisel duruma göre değişir; satış öncesinde ABD vergi mevzuatında uzman bir mali müşavir (CPA) veya avukata ve Türkiye\'deki mali müşavirinize başvurun. Rakamlar belirtilen tarihlerdeki resmi ve üçüncü taraf kaynaklardan alınmıştır ve değişebilir.'

S = {
    'mr_md': ('MIAMI REALTORS®: Miami Condo Sales Rise as Ultra-Luxury Market Breaks Annual Records (Miami-Dade, Kasım 2026 verisi, 15 Aralık 2026)', 'https://www.miamirealtors.com/2026/12/15/miami-condo-sales-rise-as-ultra-luxury-market-breaks-annual-records/'),
    'mr_bw': ('MIAMI REALTORS®: Broward $1 Million-Plus Single-Family Home Sales Increase in November (Kasım 2026 verisi, 15 Aralık 2026)', 'https://www.miamirealtors.com/2026/12/15/broward-1-million-plus-single-family-home-sales-increase-in-november/'),
    'mr_pb': ('MIAMI REALTORS®: Palm Beach County\'s Ultra-Luxury Market Shatters Annual Sales Records (Kasım 2026 verisi, 15 Aralık 2026)', 'https://www.miamirealtors.com/2026/12/15/palm-beach-countys-ultra-luxury-market-shatters-annual-sales-records/'),
    'wpj': ('World Property Journal: Miami\'s Ultra-Luxury Housing Market Breaks Annual Sales Records in 2026 (Aralık 2026)', 'https://www.worldpropertyjournal.com/real-estate-news/united-states/miami-beach/miami-2026-luxury-home-sales-data-miami-realtors-2026-housing-data-alfredo-pujol-miami-home-sales-data-december-2026-miami-2026-condo-sales-data-14916.php'),
    'echo_bw': ('Echo Fine Properties: Broward County Condos & Townhomes Market Update, Kasım 2026 (16 Aralık 2026)', 'https://www.echofineproperties.com/broward-county-condos-townhomes-market-update-november-2026/'),
    'pop': ('Florida Office of Economic and Demographic Research: Total County Population, 1 Nisan 2025 tahmini (Florida Demographic Estimating Conference, Aralık 2025)', 'https://www.edr.state.fl.us/Content/population-demographics/data/CountyPopulation_2025.pdf'),
    'pa_md': ('Miami-Dade Property Appraiser: 2025 Adopted Millage Rates', 'https://www.miamidadepa.gov/resources-pa/library/reports/millage/2025-adopted-millage-chart.pdf'),
    'pa_bw': ('Broward County Property Appraiser: Millage Rates (2025)', 'https://bcpa.net/millage.asp'),
    'pa_pb': ('Palm Beach County Property Appraiser: 2025 Final vs Proposed Millage Rates', 'https://pbcpao.gov/pdf/taxroll/2025_Final_vs_Proposed_Millage_Rates.pdf'),
    'bl': ('Greater Miami Convention & Visitors Bureau: Brightline (Aralık 2026 erişimi)', 'https://www.miamiandbeaches.com/l/transportation/brightline/4989'),
    'fema': ('FEMA Flood Map Service Center', 'https://msc.fema.gov/portal/search'),
    'fdle': ('Florida Department of Law Enforcement: UCR Offense Data', 'https://www.fdle.state.fl.us/FSAC/Data-Statistics/UCR-Offense-Data'),
    'sch_md': ('Miami-Dade County Public Schools', 'https://www.dadeschools.net/'),
    'sch_bw': ('Broward County Public Schools', 'https://www.browardschools.com/'),
    'sch_pb': ('The School District of Palm Beach County', 'https://www.palmbeachschools.org/'),
    # satış rehberi
    'firpta': ('IRS: FIRPTA Withholding (Aralık 2026 erişimi)', 'https://www.irs.gov/individuals/international-taxpayers/FIRPTA-withholding'),
    'i8288': ('IRS: Instructions for Form 8288 (01/2026)', 'https://www.irs.gov/instructions/i8288'),
    'usc897': ('26 U.S. Code § 897: Disposition of investment in United States real property', 'https://uscode.house.gov/us/usc/t26/s897/'),
    'nra_rp': ('IRS: Nonresident Aliens, Real Property Located in the U.S. (Aralık 2026 erişimi)', 'https://www.irs.gov/individuals/international-taxpayers/nonresident-aliens-real-property-located-in-the-u-s'),
    'tfe': ('Taxes for Expats: Capital gains tax for nonresident aliens, US stocks, property & FIRPTA (16 Ekim 2026; 2025 vergi yılı rakamları)', 'https://www.taxesforexpats.com/articles/foreign-nationals/do-non-residents-pay-capital-gains-tax-us.html'),
    'treaty': ('IRS: ABD–Türkiye Çifte Vergilendirmeyi Önleme Anlaşması, Teknik Açıklama (1996)', 'https://irs.gov/pub/irs-trty/turkey-technical-explanation-1996.pdf'),
    'dor': ('Florida Department of Revenue: Documentary Stamp Tax Overview', 'https://floridarevenue.com/taxes/tutorial/tutorial_docs/docStampTaxOverview.pdf'),
    'stewart': ('Stewart Title: Florida Real Estate Practices (Aralık 2026 erişimi)', 'https://assets.stewart.com/en/real-estate-practices/florida.html'),
    'hauseit': ('Hauseit: Who Pays for Title Insurance in Florida? (14 Eylül 2022)', 'https://hauseit.com/who-pays-for-title-insurance-florida'),
    'nar': ('National Association of REALTORS®: What the NAR Settlement Means for Home Buyers and Sellers (Aralık 2026 erişimi)', 'https://www.nar.realtor/the-facts/what-the-nar-settlement-means-for-home-buyers-and-sellers'),
}


def rsrc(i, name):
    r = rep(i)['sales']['src']
    return (f'Redfin: {name} Housing Market (28 Ekim 2026 erişimi)', re.search(r'href="([^"]+)"', r).group(1))


def zsrc(i, name):
    r = rep(i)['rent']['src']
    return (f'Zillow Rental Market Trends: {name} (26 Ekim 2026)', re.search(r'href="([^"]+)"', r).group(1))


def mills(m):
    return f'{m:.4f}'.replace('.', ',')


CITIES = [('brickell', 'Brickell', 'Miami-Dade'), ('coral-gables', 'Coral Gables', 'Miami-Dade'), ('aventura', 'Aventura', 'Miami-Dade'), ('doral', 'Doral', 'Miami-Dade'),
          ('fort-lauderdale', 'Fort Lauderdale', 'Broward'), ('hollywood', 'Hollywood', 'Broward'), ('weston', 'Weston', 'Broward'), ('pembroke-pines', 'Pembroke Pines', 'Broward'),
          ('boca-raton', 'Boca Raton', 'Palm Beach'), ('delray-beach', 'Delray Beach', 'Palm Beach'), ('west-palm-beach', 'West Palm Beach', 'Palm Beach'), ('jupiter', 'Jupiter', 'Palm Beach')]


# ---------------------------------------------------------------- Rehber 1: üç ilçe karşılaştırması
def build_county():
    cs = {k: S[k] for k in ('mr_md', 'mr_bw', 'mr_pb', 'wpj', 'echo_bw', 'pop', 'pa_md', 'pa_bw', 'pa_pb', 'bl', 'sch_md', 'sch_bw', 'sch_pb', 'fdle', 'fema')}
    for i, n, _ in CITIES:
        cs['r_' + i] = rsrc(i, n)
    for i, n, _ in CITIES:
        cs['z_' + i] = zsrc(i, n)
    stats = [
        ('$650–700 bin', 'Üç ilçede müstakil ev medyanı', 'Kasım 2026: Broward $650.000 (+%8,3), Palm Beach $673.000 (+%11,2), Miami-Dade $700.000 (+%4,3). Kaynak: ' + link(S['mr_md'][1], 'MIAMI REALTORS®') + '.'),
        ('$257.000', 'Broward\'da kondominyum medyanı', 'Kasım 2026; yıllık −%2 ve üç ilçenin en düşüğü. Palm Beach $302.000, Miami-Dade $397.490. Kaynak: ' + link(S['mr_bw'][1], 'MIAMI REALTORS®') + ', ' + link(S['echo_bw'][1], 'Echo Fine Properties') + '.'),
        ('%53,8', 'Palm Beach\'te nakit alım oranı', 'Kasım 2026; Broward\'da %40,2, Miami-Dade\'de %37,3. Kaynak: ' + link(S['mr_pb'][1], 'MIAMI REALTORS®') + '.'),
    ]
    county_rows = [
        ['Müstakil ev medyanı', '$700.000 <small>(+%4,3)</small>', '$650.000 <small>(+%8,3)</small>', '$673.000 <small>(+%11,2)</small>'],
        ['Kondominyum medyanı', '$397.490 <small>(+%0,63)</small>', '$257.000 <small>(−%2)</small>', '$302.000 <small>(−%5,6)</small>'],
        ['Satış adedi: müstakil / kondominyum', '664 / 788', '757 / 699', '875 / 610'],
        ['Stok süresi: müstakil / kondominyum', '5,5 ay / 13,1 ay', '4,4 ay / 10,9 ay', '4,9 ay / 9,1 ay'],
        ['Medyan satış süresi: müstakil / kondominyum', '85 gün / 106 gün', '74 gün / 102 gün', '74 gün / 94 gün'],
        ['Nakit alım oranı', '%37,3', '%40,2', '%53,8'],
        ['Nüfus (1 Nisan 2025 tahmini)', '2.814.927', '1.993.535', '1.556.161'],
    ]
    t1 = table('Üç ilçe, <em>yan yana</em>', ['Kasım 2026', 'Miami-Dade', 'Broward', 'Palm Beach'], county_rows,
               'Piyasa verileri: MIAMI REALTORS®, Kasım 2026 (15 Aralık 2026 yayımı); parantez içinde yıllık değişim. Broward kondominyum medyanı Echo Fine Properties\'in 16 Aralık 2026 raporuyla da doğrulanmıştır. Nüfus: Florida EDR, 1 Nisan 2025 tahmini.')
    rows = []
    for i, n, c in CITIES:
        r = rep(i)
        s = r['sales']
        med, chg = re.match(r'(.*?) <small>\((?:yıllık )?(.*?)\)</small>', row(s, 'Medyan satış fiyatı')).groups()
        ppsf = row(s, 'Fit kare fiyatı').split(' ≈')[0]
        t = r['tax']
        tx = mills(t['mills']) + ('–' + mills(t['mills_hi']) if t.get('mills_hi') else '')
        rows.append([hood(i, n), c, med.replace('yaklaşık ', '≈ ') + f'<br><small>{chg}</small>', ppsf, usd(r['rent']['avg']), tx])
    t2 = table('12 bölgede <em>fiyat, kira ve vergi</em>', ['Bölge', 'İlçe', 'Medyan satış', 'Fiyat / ft²', 'Ortalama kira (aylık)', 'Emlak vergisi (mill, 2025)'], rows,
               'Satış: Redfin, 28 Ekim 2026 erişimi (Eylül 2026 itibarıyla son 3 ay; "≈" işaretli satırda Redfin yuvarlanmış değer yayımlıyor). Kira: Zillow, 26 Ekim 2026 (Brickell için 33131 posta kodu). Emlak vergisi: ilgili ilçe Property Appraiser\'ının 2025 toplam oranı; 1 mill, vergi değerinin binde biridir. Aralık verilen bölgelerde oran, mülkün bağlı olduğu özel bölgeye göre değişir.')
    sections = [
        ('01', 'Kısa cevap', [
            'Güney Florida, kuzeyden güneye Palm Beach, Broward ve Miami-Dade olmak üzere üç ilçeden oluşur. Kasım 2026\'da müstakil ev medyanları birbirine yakındı ($650.000–700.000); asıl fark kondominyumda: Miami-Dade\'de medyan $397.490 iken Broward\'da $257.000, Palm Beach\'te $302.000.',
            'Stok tablosu da farklı: Miami-Dade\'de satıştaki kondominyumlar mevcut satış hızıyla 13,1 ayda tükenirken bu süre Broward\'da 10,9, Palm Beach\'te 9,1 ay. Üç ilçede de müstakil ev stoku 4,4–5,5 ay ile daha dar.',
            'İlçe ortalaması tek başına karar için yeterli değildir: aynı ilçe içindeki iki şehir arasında fiyat, aidat ve emlak vergisi oranı ilçeler arasındaki farktan daha büyük olabilir. Bu yüzden aşağıda 12 bölgeyi de yan yana koyduk.',
        ], ['mr_md', 'mr_bw', 'mr_pb']),
        ('02', 'Fiyatlar: müstakil ev ve kondominyum', [
            '<strong>Müstakil ev:</strong> Kasım 2026\'da medyan Miami-Dade\'de $700.000 (+%4,3), Palm Beach\'te $673.000 (+%11,2), Broward\'da $650.000 (+%8,3). Yıllık artış en hızlı Palm Beach\'te.',
            '<strong>Kondominyum:</strong> Medyan Miami-Dade\'de $397.490 (+%0,63), Palm Beach\'te $302.000 (−%5,6), Broward\'da $257.000 (−%2). Bu fark, ilçelerin kondominyum stokunun yaşı, büyüklüğü ve konumundaki farkları yansıtıyor olabilir; medyan, satılan dairelerin karışımına bağlıdır.',
            '<strong>Ne anlama gelir?</strong> Kondominyumda düşük medyan cazip görünebilir; ancak eski binalarda aidat, yapısal yedek akçe (SIRS) ve milestone denetimi kaynaklı özel aidat riski daha belirgin olabilir. Teklif öncesinde binanın bütçesini, yedek akçe çalışmasını ve planlanan özel aidatları isteyin.',
        ], ['mr_md', 'mr_bw', 'mr_pb', 'echo_bw']),
        ('03', 'Piyasa hızı ve pazarlık payı', [
            '<strong>Satış süresi:</strong> İlandan kapanışa medyan süre müstakil evde Broward ve Palm Beach\'te 74 gün, Miami-Dade\'de 85 gün; kondominyumda Palm Beach\'te 94, Broward\'da 102, Miami-Dade\'de 106 gün (Kasım 2026).',
            '<strong>Stok:</strong> Kaynağa göre 6–9 aylık stok dengeli kabul edilir. Buna göre üç ilçede de kondominyumda alıcının, müstakil evde satıcının eli daha güçlüdür; kondominyum tarafında bu durum en belirgin olarak Miami-Dade\'de görülür.',
            '<strong>Nakit alım:</strong> Kapanan satışların Palm Beach\'te %53,8\'i, Broward\'da %40,2\'si, Miami-Dade\'de %37,3\'ü nakit. Kondominyumda bu oran Palm Beach\'te %63,6\'ya, Broward\'da %52,7\'ye çıkıyor. Kredili alım yapacaksanız, nakit tekliflerle rekabette ön onay belgesi ve kısa inceleme süreleri önem kazanır.',
        ], ['mr_md', 'mr_bw', 'mr_pb', 'wpj']),
        ('04', 'Emlak vergisi: fark ilçede değil, şehirde', [
            'Florida\'da emlak vergisi oranı ilçe, belediye, okul bölgesi ve özel bölgelerin oranlarının toplamıdır; bu yüzden aynı ilçede bile şehirden şehre değişir. 2025 toplam oranları tablodaki 12 bölgede 15,9229 mill (Boca Raton) ile 22,0571 mill (Hollywood\'un bazı kesimleri) arasında.',
            '<strong>Örnek:</strong> Vergi değeri $500.000 olan bir mülk için yıllık emlak vergisi, 16 mill\'lik bir oranda yaklaşık $8.000, 20 mill\'lik bir oranda yaklaşık $10.000 eder. Çöp ve benzeri ek kalemler (non-ad valorem) bu tutara dahil değildir.',
            '<strong>Homestead:</strong> Birincil konut indirimi ve yıllık değer artışı sınırı üç ilçede de aynı eyalet kurallarıyla uygulanır, ancak yalnızca evde sürekli oturan sahiplere verilir. Yatırım amaçlı alımda vergi değeri satın alma sonrasında piyasa değerine yakın yeniden belirlenir; hesaplamayı satış fiyatı üzerinden yapın. <a href="/yatirim/">Net getiri hesaplayıcısı</a> bu kalemi ayrıca sorar.',
        ], ['pa_md', 'pa_bw', 'pa_pb']),
        ('05', 'Ulaşım: havalimanları ve Brightline', [
            '<strong>Havalimanları:</strong> Her ilçenin kendi uluslararası havalimanı vardır: Miami (MIA), Fort Lauderdale-Hollywood (FLL) ve Palm Beach (PBI). İstanbul\'dan direkt seferler Miami\'ye iner; bu nedenle sık seyahat edenler için MIA\'ya uzaklık bir kriterdir. Ayrıntılar <a href="/rehberler/neden-miami/">Neden Miami?</a> rehberinde.',
            '<strong>Brightline:</strong> Hızlı tren Güney Florida\'da Miami, Aventura, Fort Lauderdale, Boca Raton ve West Palm Beach istasyonlarında durur ve Orlando\'ya devam eder; yoğun saatlerde yaklaşık 30 dakikada bir sefer vardır. İstasyona yakın bir adres, ilçeler arasında araçsız gidip gelmeyi kolaylaştırır.',
            '<strong>Araç:</strong> İstasyon ve şehir merkezleri dışındaki bölgelerin çoğunda günlük yaşam araca bağlıdır. Ev bakarken işe, havalimanına ve sık gideceğiniz yerlere olan sürüş süresini farklı saatlerde ölçün.',
        ], ['bl']),
        ('06', 'Her ilçenin öne çıkan özellikleri', [
            '<strong>Miami-Dade:</strong> Yüksek katlı kondominyumların yoğunlaştığı ' + hood('brickell', 'Brickell') + ', Downtown ve Edgewater; tarihî dokusu ve geniş ağaçlı caddeleriyle ' + hood('coral-gables', 'Coral Gables') + '; alışveriş ve marina odaklı ' + hood('aventura', 'Aventura') + '; ticaret ve lojistik bölgesine yakın ' + hood('doral', 'Doral') + '. Yeni proje (pre-construction) arzının büyük bölümü bu ilçededir; liste <a href="/yeni-projeler/">yeni projeler sayfasında</a>.',
            '<strong>Broward:</strong> Kanal ağı, marinaları ve Las Olas Bulvarı ile ' + hood('fort-lauderdale', 'Fort Lauderdale') + '; okyanus kıyısındaki Broadwalk ile ' + hood('hollywood', 'Hollywood') + '; göller etrafında planlanmış siteleriyle ' + hood('weston', 'Weston') + ' ve geniş müstakil ev stokuyla ' + hood('pembroke-pines', 'Pembroke Pines') + '.',
            '<strong>Palm Beach:</strong> ' + hood('boca-raton', 'Boca Raton') + ' ve plaja uzanan Atlantic Avenue\'su ile ' + hood('delray-beach', 'Delray Beach') + '; Intracoastal kıyısında dönüşen şehir merkeziyle ' + hood('west-palm-beach', 'West Palm Beach') + '; deniz feneri, Loxahatchee Nehri ve tekne kültürüyle ' + hood('jupiter', 'Jupiter') + '.',
            'Her bölgenin aidat, sigorta, sel bölgesi ve ulaşım bilgisi <a href="/mahalle-raporlari/">mahalle raporlarında</a>; 121 bölgenin tamamı bu üç ilçededir.',
        ], []),
        ('07', 'Okul, güvenlik ve sel bilgisini nereden kontrol etmeli?', [
            '<strong>Okullar:</strong> Devlet okulu ataması adrese göre yapılır ve her ilçenin ayrı okul bölgesi vardır: ' + link(S['sch_md'][1], 'Miami-Dade County Public Schools') + ', ' + link(S['sch_bw'][1], 'Broward County Public Schools') + ' ve ' + link(S['sch_pb'][1], 'The School District of Palm Beach County') + '. Sözleşmeden önce adresi resmi okul bulucuyla kontrol edin.',
            '<strong>Suç verileri:</strong> İlçe ve belediye bazında resmi veriler ' + link(S['fdle'][1], 'Florida Department of Law Enforcement (FDLE)') + ' tarafından yayımlanır.',
            '<strong>Sel bölgesi:</strong> Adres bazında ' + link(S['fema'][1], 'FEMA haritasından') + ' bakılır. Sahil ve Intracoastal kesimleri üç ilçede de yüksek riskli bölgelerdedir; sigorta teklifini teklif vermeden önce alın.',
        ], ['sch_md', 'sch_bw', 'sch_pb', 'fdle', 'fema']),
        ('08', 'Hangi ilçe size uygun? Karar için 5 soru', [
            '<strong>1. Konut tipi:</strong> Kondominyum mu, müstakil ev mi? Kondominyumda bütçe Broward ve Palm Beach\'te daha geniş seçenek sunar; Miami-Dade\'de yeni bina ve şehir merkezi seçeneği daha fazladır.',
            '<strong>2. Günlük ulaşım:</strong> İş, okul ve havalimanı nerede? Brightline istasyonuna yakınlık ilçeler arası geçişi kolaylaştırır.',
            '<strong>3. Toplam aylık maliyet:</strong> Fiyatın yanında aidat, emlak vergisi oranı, konut ve sel sigortası. Bu kalemler aynı fiyattaki iki konutu birbirinden çok farklı kılabilir.',
            '<strong>4. Kullanım amacı:</strong> Kendiniz mi oturacaksınız, kiraya mı vereceksiniz? Kısa dönem kiralama kuralları şehirden ve binadan binaya değişir.',
            '<strong>5. Yaşam tarzı:</strong> Yürünebilir şehir merkezi, tekne ve marina, golf, geniş bahçe gibi tercihleriniz. Seçenekleri daraltmak için <a href="/mahalle-testi/">mahalle testini</a> çözebilirsiniz.',
        ], []),
    ]
    faq = [
        ('Miami mi, Fort Lauderdale mı, Palm Beach mi daha ucuz?', 'Konut tipine göre değişir. Kasım 2026\'da kondominyum medyanı Broward\'da $257.000, Palm Beach\'te $302.000, Miami-Dade\'de $397.490 idi. Müstakil evde fark daha az: Broward $650.000, Palm Beach $673.000, Miami-Dade $700.000 (MIAMI REALTORS®).'),
        ('Broward ile Miami-Dade arasında emlak vergisi farkı var mı?', 'Oran ilçeden çok şehre ve özel bölgelere göre değişir. 2025 toplam oranları örneğin Aventura\'da 16,7488 mill, Brickell\'de 19,9878 mill, Weston\'da 16,2843 mill, Hollywood\'da 20,8985–22,0571 mill (ilçe Property Appraiser verileri). Homestead indirimi üç ilçede de aynı eyalet kurallarıyla uygulanır.'),
        ('Palm Beach\'ten Miami\'ye ulaşım nasıl?', 'Araçla I-95 üzerinden veya Brightline hızlı treniyle. Brightline\'ın Güney Florida istasyonları Miami, Aventura, Fort Lauderdale, Boca Raton ve West Palm Beach\'tir; yoğun saatlerde yaklaşık 30 dakikada bir sefer vardır (Greater Miami Convention & Visitors Bureau).'),
        ('Hangi ilçede satış daha hızlı?', 'Kasım 2026\'da müstakil evde medyan satış süresi Broward ve Palm Beach\'te 74 gün, Miami-Dade\'de 85 gün; kondominyumda Palm Beach\'te 94, Broward\'da 102, Miami-Dade\'de 106 gündü (MIAMI REALTORS®).'),
        ('Üç ilçenin nüfusu ne kadar?', '1 Nisan 2025 tahminine göre Miami-Dade 2.814.927, Broward 1.993.535, Palm Beach 1.556.161 (Florida Office of Economic and Demographic Research).'),
    ]
    return dict(
        slug='miami-dade-broward-palm-beach', url=BASE + '/rehberler/miami-dade-broward-palm-beach/', cs=cs,
        title='Miami-Dade, Broward, Palm Beach Karşılaştırması | Aleyna Bozoklar',
        desc='Miami mi, Fort Lauderdale mı, Palm Beach mi? Kasım 2026 verileriyle üç ilçede ev fiyatı, kondominyum medyanı, satış süresi, emlak vergisi ve ulaşım; 12 bölge yan yana.',
        og='Miami-Dade, Broward ve Palm Beach: üç ilçe karşılaştırması', headline='Miami-Dade, Broward ve Palm Beach karşılaştırması: fiyat, satış süresi, emlak vergisi ve ulaşım',
        crumb='Üç ilçe karşılaştırması', tab='Üç ilçe karşılaştırması',
        h1='<span class="ent"><span lang="en">Miami-Dade</span>, Broward mı Palm Beach mi? </span><em>Üç ilçe yan yana</em>',
        lead='Güney Florida\'nın üç ilçesinde ev fiyatları, kondominyum piyasası, satış süreleri, emlak vergisi ve ulaşım; Kasım 2026 verileri ve 12 bölgenin karşılaştırması.',
        date_iso=DATE_ISO, date=DATE, stats=stats, sections=sections, faq=faq, extra=t1 + t2,
        sources=list(cs.values()), cta=('/mahalle-raporlari/', 'Mahalle raporlarını inceleyin'), css=['report'], note=NOTE_COUNTY)


# ---------------------------------------------------------------- Rehber 2: yabancı olarak ev satmak, FIRPTA
def build_sell():
    cs = {k: S[k] for k in ('firpta', 'i8288', 'usc897', 'nra_rp', 'tfe', 'treaty', 'dor', 'stewart', 'hauseit', 'nar')}
    P = 800000
    ex_rows = [
        ['Genel oran (%15)', usd(P * 0.15), 'Alıcı konutu kendi oturumu için almıyorsa veya şartlar sağlanmıyorsa'],
        ['Konut istisnası (%10)', usd(P * 0.10), 'Satış bedeli $300.000–1.000.000 ve alıcı konutta oturma şartını sağlıyorsa'],
        ['Stopaj sertifikası (Form 8288-B)', 'IRS\'in belirlediği tutar', 'Beklenen gerçek vergi borcuna göre; IRS başvuruyu genellikle 90 günde sonuçlandırır'],
    ]
    t1 = table(f'{usd(P)} satışta <em>FIRPTA kesintisi</em>', ['Durum', 'Kapanışta kesilen tutar', 'Ne zaman?'], ex_rows,
               'Oranlar: IRS FIRPTA Withholding sayfası (Aralık 2026 erişimi). Kesinti satış bedeli (amount realized) üzerinden yapılır, kazanç üzerinden değil. Kesilen tutar nihai vergi değildir; ABD gelir vergisi beyannamesinde mahsup edilir, fazlası iade edilebilir.')
    ds = [
        ['Miami-Dade, müstakil ev', '$0,60', usd(P / 100 * 0.60)],
        ['Miami-Dade, kondominyum ve diğerleri', '$0,60 + $0,45 ek vergi', usd(P / 100 * 1.05)],
        ['Broward, Palm Beach ve diğer ilçeler', '$0,70', usd(P / 100 * 0.70)],
    ]
    t2 = table(f'{usd(P)} satışta <em>tapu harcı (documentary stamp)</em>', ['Mülk', 'Her $100 için', 'Toplam'], ds,
               'Kaynak: Florida Department of Revenue, Documentary Stamp Tax Overview. Miami-Dade\'deki $0,45 ek vergi (surtax) yalnızca müstakil ev devrinde alınmaz. Florida\'da tapu harcını genellikle satıcı öder (Stewart Title).')
    stats = [
        ('%15', 'Genel FIRPTA kesinti oranı', 'Satış bedeli üzerinden; alıcı konutta oturacaksa $300.000\'e kadar %0, $300.000–1.000.000 arasında %10. Kaynak: ' + link(S['firpta'][1], 'IRS') + '.'),
        ('20 gün', 'Kesintinin IRS\'e ödenme süresi', 'Alıcı, Form 8288 ile kesilen tutarı devirden sonraki 20. güne kadar IRS\'e öder. Kaynak: ' + link(S['i8288'][1], 'IRS Form 8288 talimatı') + ' (01/2026).'),
        ('90 gün', 'Stopaj sertifikasında IRS\'in olağan karar süresi', 'Form 8288-B başvurusu, gerekli tüm bilgiler alındıktan sonra. Kaynak: ' + link(S['firpta'][1], 'IRS') + '.'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            'ABD\'de vergi açısından yabancı sayılan bir satıcı Miami\'deki konutunu sattığında, alıcı kapanışta satış bedelinin genellikle %15\'ini kesip IRS\'e öder. Buna FIRPTA stopajı denir. $800.000\'lık bir satışta bu, kapanışta elinize geçmeyen $120.000 demektir.',
            'Bu kesinti nihai vergi değil, bir ön ödemedir. Gerçek vergi kazanç üzerinden hesaplanır; satıcı ertesi yıl ABD\'de Form 1040-NR beyannamesi verir, kesintiyi mahsup eder ve fazlasını iade alabilir.',
            'Beklenen vergi kesintiden belirgin şekilde düşükse, kapanıştan önce IRS\'e Form 8288-B ile stopaj sertifikası başvurusu yaparak kesintiyi azaltmak mümkündür. Bunun için zamanlama ve ABD vergi numarası (ITIN) planlaması kritiktir.',
        ], ['firpta', 'tfe']),
        ('02', 'FIRPTA nedir, kesintiyi kim yapar?', [
            '<strong>Yasal dayanak:</strong> Foreign Investment in Real Property Tax Act (FIRPTA) uyarınca yabancı bir kişinin ABD\'deki gayrimenkulü satmasından doğan kazanç, ABD\'de ticari faaliyetle bağlantılı gelir gibi vergilendirilir (26 U.S.C. § 897). Stopaj, bu verginin tahsilini güvenceye almak için öngörülmüştür.',
            '<strong>Sorumlu taraf:</strong> Kesinti yükümlülüğü yasal olarak alıcıdadır. Alıcı Form 8288 ve 8288-A\'yı doldurur, kesilen tutarı devirden sonraki 20. güne kadar IRS\'e öder. Uygulamada bu işlemler genellikle kapanışı yürüten tapu veya kapanış şirketi aracılığıyla yapılır.',
            '<strong>Kimler yabancı sayılır?</strong> Vergi açısından ABD\'de yerleşik olmayan bireyler ve yabancı şirketler. ABD vatandaşları ve vergi açısından yerleşik kişiler (green card sahipleri dahil) FIRPTA kesintisine tabi değildir; kapanışta bunu belgeleyen bir beyan imzalanır. Mülk bir LLC üzerinden tutuluyorsa durum yapıya göre değişir; vergi danışmanınıza başvurun.',
            '<strong>Ortak mülkiyet:</strong> Mülk birden fazla yabancı kişiye aitse, kesinti kredisinin nasıl paylaştırılacağına dair talep devirden sonraki 10. güne kadar yapılmalıdır; yapılmazsa kredi eşit bölünür.',
        ], ['usc897', 'i8288', 'firpta']),
        ('03', 'Oranlar ve konut istisnası', [
            '<strong>%15:</strong> Genel oran, satış bedelinin tamamı üzerinden.',
            '<strong>%10:</strong> Satış bedeli $300.000\'ü aşıyor ancak $1.000.000\'u aşmıyorsa ve alıcı konutta oturma şartını sağlıyorsa.',
            '<strong>%0:</strong> Satış bedeli $300.000 veya altındaysa ve alıcı konutta oturma şartını sağlıyorsa.',
            '<strong>Oturma şartı:</strong> Alıcının, devirden sonraki ilk iki 12 aylık dönemin her birinde konutun kullanıldığı günlerin en az %50\'sinde orada oturmayı kesin olarak planlaması gerekir. Bu istisna alıcının beyanına dayanır; alıcı yatırımcıysa uygulanmaz.',
        ], ['firpta']),
        ('04', 'Kesintiyi azaltmak: Form 8288-B ve ITIN', [
            '<strong>Stopaj sertifikası:</strong> Satıcı veya alıcı, IRS\'ten kesintinin beklenen gerçek vergiye göre azaltılmasını Form 8288-B ile isteyebilir. IRS başvuruyu, gerekli tüm bilgiler alındıktan sonra genellikle 90 gün içinde sonuçlandırır. Zararına satışta veya kazancın küçük olduğu durumlarda bu başvuru kapanışta bağlanacak tutarı ciddi ölçüde azaltabilir.',
            '<strong>Başvuru kapanışta bekliyorsa:</strong> Kesinti yine kapanışta yapılır, ancak alıcının tutarı IRS\'e ödeme süresi, IRS\'in kararını postaladığı tarihten sonraki 20. güne kadar ertelenir. Bu süre içinde tutarın nerede ve nasıl tutulacağını kapanış şirketiyle önceden netleştirin.',
            '<strong>ITIN:</strong> Geçerli bir nedeni olmayan yabancı satıcı, bağlayıcı bir satış sözleşmesi imzalanmadan ITIN alamaz; IRS daha önceki başvuruları reddeder. Sözleşme imzalandıktan sonra Form W-7 ile (Exception #4) başvurulur; 8288-B ile birlikte yapılan ITIN başvurusu 10 gün içinde işleme alınır.',
            '<strong>Pratik sıra:</strong> İlana çıkmadan önce bir ABD vergi danışmanıyla tahmini vergiyi hesaplayın; sözleşme imzalanır imzalanmaz W-7 ve 8288-B başvurularını hazırlayın. Yurt dışında yaşayan satıcı, IRS yazışmalarının kapanış şirketine gitmesi için formda o şirketi belirtebilir.',
        ], ['firpta', 'i8288']),
        ('05', 'Gerçek vergi: kazanç nasıl vergilendirilir?', [
            '<strong>Beyanname:</strong> Satış yılını izleyen dönemde Form 1040-NR verilir; satış kazancı beyan edilir ve FIRPTA kesintisi ödenmiş vergi olarak mahsup edilir. Kesinti vergiden fazlaysa fark iade edilir. 2025 vergi yılı için ABD\'de maaş geliri olmayanların son başvuru tarihi 15 Haziran 2026 idi.',
            '<strong>Uzun dönem kazanç:</strong> Bir yıldan uzun süre elde tutulan mülkte kazanç %0, %15 ve %20 oranlarına tabi olabilir. 2025 vergi yılında bekâr bir mükellef için %15 dilimi $48.351\'de başlıyor, %20 dilimi $533.400\'ün üzerinde uygulanıyordu; dilimler her yıl güncellenir.',
            '<strong>Kısa dönem kazanç:</strong> Bir yıl veya daha kısa süre elde tutulan mülkte kazanç, normal artan oranlı gelir vergisi tarifesine tabidir.',
            '<strong>Kiraya verilmiş mülk:</strong> Kiralama döneminde amortisman ayrıldıysa, bu kısma isabet eden kazanç (unrecaptured Section 1250 gain) en fazla %25 oranla vergilendirilebilir.',
            '<strong>Örnek (kaynaktaki hesap):</strong> $500.000\'lık satışta kapanışta $75.000 kesilir. Nihai vergi $30.248 çıkarsa satıcı 1040-NR ile $44.752 iade talep edebilir. Florida\'da bireyler için eyalet gelir vergisi yoktur; bu nedenle ayrıca bir eyalet beyannamesi gerekmez (bkz. <a href="/rehberler/neden-miami/">Neden Miami?</a>).',
        ], ['tfe', 'usc897']),
        ('06', 'Türkiye\'de yaşıyorsanız', [
            'ABD–Türkiye çifte vergilendirmeyi önleme anlaşmasına göre, bir ülkenin yerleşiğinin diğer ülkedeki gayrimenkulü satmasından doğan kazanç, gayrimenkulün bulunduğu ülkede vergilendirilebilir. Yani Miami\'deki konutun satış kazancı üzerinde ABD\'nin vergilendirme hakkı vardır.',
            'Türkiye\'de tam mükellefseniz aynı kazanç için Türkiye\'de de beyan yükümlülüğü doğabilir; ABD\'de ödenen verginin Türkiye\'deki vergiden mahsubu anlaşma ve Türk mevzuatındaki şartlara bağlıdır. Satış öncesinde Türkiye\'deki mali müşavirinizle hangi belgelerin (1040-NR, IRS ödeme kayıtları, kapanış belgesi) saklanması gerektiğini netleştirin.',
            'Satış bedelinin Türkiye\'ye transferi, kur ve banka belgeleri de bu planlamanın parçasıdır.',
        ], ['treaty']),
        ('07', 'Satıcının diğer masrafları', [
            '<strong>Tapu harcı (documentary stamp tax):</strong> Florida\'da tapu devrinde her $100 için $0,70; Miami-Dade\'de $0,60 artı müstakil ev dışındaki mülklerde $0,45 ek vergi. Bu harcı Florida\'da genellikle satıcı öder. $800.000\'lık bir kondominyumda Miami-Dade\'de $8.400, Broward veya Palm Beach\'te $5.600 eder.',
            '<strong>Tapu sigortası (owner\'s title policy):</strong> Kimin ödeyeceği ilçeye göre değişir; Miami-Dade ve Broward\'da genellikle alıcı, Florida\'nın çoğu diğer ilçesinde satıcı öder. Taraflar sözleşmede farklı karar verebilir.',
            '<strong>Komisyon:</strong> Emlak danışmanı ücretleri yasayla belirlenmez ve tamamen pazarlığa açıktır; 17 Ağustos 2024\'ten bu yana alıcıyla yapılan yazılı temsil sözleşmelerinde de bu açıkça yazılır. Listeleme sözleşmesinde hangi tarafa ne ödeneceğini yazılı görün.',
            '<strong>Diğer:</strong> Emlak vergisinin kapanış tarihine kadar olan payı, kondominyumda dernek belgeleri ve tahmin mektubu ücretleri, kalan kredi borcu ve avukat ücreti. Kesin liste kapanış şirketinin hazırladığı hesap dökümünde (closing statement) yer alır.',
        ], ['dor', 'stewart', 'hauseit', 'nar']),
        ('08', 'Mülkünüz kiradaysa', [
            'Yabancı bir mal sahibinin kira geliri, ticari faaliyetle bağlantılı sayılmadığında brüt tutar üzerinden %30 (veya anlaşmadaki daha düşük oran) ile vergilendirilir. Mal sahibi 871(d) seçimini yaparsa net kira geliri artan oranlı tarifeyle vergilendirilir ve giderler düşülebilir; bu durumda kiracıya veya yönetim şirketine Form W-8ECI verilir ve her yıl 1040-NR beyan edilir.',
            'Beyannameyi asıl süresinden 16 aydan fazla gecikmeyle veren yabancı mükellef, IRS\'ten muafiyet almadıkça gider indirimi yapamaz. Satış yılında bu kayıtlar kazanç hesabını da etkiler; kira yıllarının beyannamelerini satıştan önce gözden geçirin.',
            'Satışta kiracı varsa, mevcut kira sözleşmesinin ve depozitonun alıcıya nasıl devredileceği satış sözleşmesinde açıkça yer almalıdır. Kiralık mülkün getirisini hesaplamak için <a href="/yatirim/">yatırım sayfasındaki hesaplayıcıyı</a> kullanabilirsiniz.',
        ], ['nra_rp']),
    ]
    faq = [
        ('Yabancı olarak Miami\'de ev satarken ne kadar vergi kesilir?', 'Kapanışta alıcı, satış bedelinin genellikle %15\'ini FIRPTA stopajı olarak keser. Alıcı konutta oturacaksa satış bedeli $300.000\'e kadar kesinti yapılmaz, $300.000–1.000.000 arasında %10 kesilir (IRS). Bu nihai vergi değildir; 1040-NR beyannamesinde mahsup edilir.'),
        ('FIRPTA kesintisi geri alınabilir mi?', 'Evet. Kesinti bir ön ödemedir; satıcı Form 1040-NR ile gerçek vergisini hesaplar, kesinti fazlaysa farkı iade alır. Kapanıştan önce Form 8288-B ile stopaj sertifikası alınarak kesinti baştan azaltılabilir.'),
        ('FIRPTA için ITIN ne zaman alınır?', 'Bağlayıcı satış sözleşmesi imzalandıktan sonra, Form W-7 ile. IRS sözleşmeden önceki başvuruları reddeder; 8288-B ile birlikte yapılan ITIN başvurusu 10 gün içinde işleme alınır (IRS).'),
        ('Miami-Dade\'de tapu harcı ne kadar?', 'Her $100 için $0,60; müstakil ev dışındaki mülklerde ayrıca $0,45 ek vergi. Florida\'nın diğer ilçelerinde oran her $100 için $0,70 (Florida Department of Revenue). Harcı genellikle satıcı öder.'),
        ('Türkiye\'de yaşıyorum; Miami\'deki evin satış kazancı için Türkiye\'de de vergi öder miyim?', 'ABD–Türkiye çifte vergilendirmeyi önleme anlaşmasına göre kazanç ABD\'de vergilendirilebilir. Türkiye\'de tam mükellefseniz Türkiye\'de de beyan yükümlülüğü doğabilir ve ABD\'de ödenen vergi şartlara bağlı olarak mahsup edilebilir. Bu bilgi vergi tavsiyesi değildir; Türkiye\'deki mali müşavirinize danışın.'),
    ]
    return dict(
        slug='yabanci-olarak-ev-satmak-firpta', url=BASE + '/rehberler/yabanci-olarak-ev-satmak-firpta/', cs=cs,
        title='Yabancı Olarak Miami\'de Ev Satmak: FIRPTA ve Vergiler | Aleyna Bozoklar',
        desc='Yabancı olarak Miami\'de ev satarken ne kadar vergi kesilir? FIRPTA %15 stopajı ve istisnaları, Form 8288-B, ITIN, 1040-NR, tapu harcı ve satıcı masrafları.',
        og='Yabancı olarak Miami\'de ev satmak: FIRPTA ve vergiler', headline='Yabancı olarak Miami\'de ev satmak: FIRPTA stopajı, gerçek vergi ve satıcı masrafları',
        crumb='Ev satmak ve FIRPTA', tab='Ev satmak ve FIRPTA',
        h1='<span class="ent">Yabancı olarak <span lang="en">Miami</span>\'de ev satmak: </span><em>FIRPTA ve vergiler</em>',
        lead='Kapanışta ne kadar kesilir, kesinti nasıl azaltılır ve geri alınır, gerçek vergi nasıl hesaplanır, tapu harcını kim öder? Türkiye\'de yaşayan satıcılar için adım adım.',
        date_iso=DATE_ISO, date=DATE, stats=stats, sections=sections, faq=faq, extra=t1 + t2,
        sources=list(cs.values()), cta=('/#iletisim', 'Satış öncesi görüşme planlayın'), css=['report'], note=NOTE_SELL)


GUIDES = [build_county, build_sell]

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
