# -*- coding: utf-8 -*-
"""Haftalık rehber sayfaları (14 Aralık 2026 haftası): Miami'de emlak vergisi ve homestead (Amendment 3); kondominyumda milestone denetimi ve SIRS.

Şablon: rehberler/index.html, düzen: neden-miami. Her rakam kaynağı ve tarihiyle burada tutulur.
Kullanım: python3 tools/build_guides_2026_12_14.py
"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
BASE = 'https://miamievim.com'
NOTE_TAX = 'Bu sayfa genel bilgilendirme amaçlıdır; vergi, hukuk veya finansman tavsiyesi değildir. Amendment 3\'ün uygulama ayrıntıları 2027 yasama döneminde çıkarılacak uygulama yasasıyla netleşecektir; vergi oranları her yıl yeniden belirlenir. Kendi mülkünüz için ilçe emlak değerleme ofisine (Property Appraiser) ve bir vergi danışmanına başvurun.'
NOTE_CONDO = 'Bu sayfa genel bilgilendirme amaçlıdır; hukuk, mühendislik veya finansman tavsiyesi değildir. Bina belgelerinin ve satış sözleşmesinin değerlendirilmesi için bir Florida avukatına, yapı durumunun değerlendirilmesi için lisanslı bir mühendise başvurun.'


def link(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{E(t)}</a>'


def hood(i, name):
    return f'<a href="/mahalle-raporlari/{i}/">{E(name)}</a>'


# Ortak kaynaklar (Aralık 2026 erişimi)
S = {
    'chamber': ('Florida Chamber of Commerce: Florida\'s 2026 Property Tax Amendment 3 (Aralık 2026 erişimi)', 'https://www.flchamber.com/amendment3'),
    'ns13': ('Spectrum News 13: Amendment 3 passes with 62% of the votes (4 Kasım 2026)', 'https://mynews13.com/fl/orlando/news/2026/11/04/amendment--raises-florida-homestead-exemption-starting-in-0'),
    'pt113': ('Florida Department of Revenue: PT-113, Property Tax Information for Homestead Exemption (R. 08/25)', 'https://www.floridarevenue.com/property/documents/pt113.pdf'),
    'soh': ('Florida Department of Revenue: Save Our Homes Assessment Limitation (Ocak 2026 revizyonu)', 'https://floridarevenue.com:443/property/Documents/SaveOurHomes.pdf'),
    'mdreq': ('Miami-Dade Property Appraiser: Exemption Requirements', 'https://www.miamidade.gov/resources-pa/library/guidelines/exemption-requirements.pdf'),
    'mdfaq': ('Miami-Dade Property Appraiser: Exemptions FAQ', 'https://miamidade.gov/pa/faq_exemptions.asp'),
    'mdrent': ('Miami-Dade Property Appraiser: Homestead Exemption and Renting Your Property', 'https://www.miamidade.gov/resources-pa/library/flyers/homestead-exemption-renting-property.pdf'),
    'mdport': ('Miami-Dade Property Appraiser: Portability', 'https://www.miamidadepa.gov/pa/benefit/portability.page'),
    'mdcap': ('Miami-Dade Value Adjustment Board: 10% Cap memorandum, Fla. Stat. 193.1555 (29 Nisan 2021)', 'https://www.miamidadeclerk.gov/resources-clerk/library/vab/Memorandum_10_Cap.pdf'),
    'mdmill': ('Miami-Dade Property Appraiser: 2026 Proposed Millage Rate Comparison', 'https://www.miamidadepa.gov/resources-pa/library/reports/certification/2026-proposed-millage-rate-comparison.pdf'),
    'mdtc': ('Miami-Dade Tax Collector: Property Tax, ödeme ve indirim takvimi', 'https://www.miamidade.gov/taxcollector/property-tax-about.asp'),
    'fs553': ('Florida Statutes 553.899: Mandatory structural inspections for condominium and cooperative buildings (2026 sürümü)', 'https://m.flsenate.gov/Statutes/553.899'),
    'fs718503': ('Florida Statutes 718.503: Developer and nondeveloper disclosure prior to sale (2026 sürümü)', 'https://www.flsenate.gov/Laws/Statutes/2026/718.503'),
    'hb913': ('Florida House of Representatives: CS/CS/HB 913 final bill analysis, ch. 2025-175 (26 Haziran 2025)', 'https://www.flsenate.gov/Session/Bill/2025/913/Analyses/h0913z1.HAT.PDF'),
    'dbpr': ('Florida DBPR: Condominium Information & Resources, Timeline (Aralık 2026 erişimi)', 'https://condos.myfloridalicense.com/timeline/'),
    'hm2026': ('Hamilton Mikes: Florida Condominium Law Changes, 2026 Session Update (Aralık 2026 erişimi)', 'https://hamiltonmikes.com/legislative-updates/florida-condominium-law-changes/'),
}


def pick(*keys):
    return {k: S[k] for k in keys}


# ---------------------------------------------------------------- Rehber 1: emlak vergisi ve homestead
CS1 = pick('ns13', 'chamber', 'pt113', 'soh', 'mdreq', 'mdfaq', 'mdrent', 'mdport', 'mdcap', 'mdmill', 'mdtc')


def build_tax():
    url = BASE + '/rehberler/miami-emlak-vergisi-homestead/'
    stats = [
        ('$150.000', '2027\'de homestead muafiyeti (okul dışı vergiler)', '3 Kasım 2026\'da yaklaşık %62 oyla kabul edilen Amendment 3 ile oturulan evin (homestead) okul dışı vergilerdeki muafiyeti yaklaşık $50.000\'dan 2027\'de $150.000\'a, 2028\'de $250.000\'a çıkar. Kaynak: ' + link(CS1['ns13'][1], 'Spectrum News 13') + ', ' + link(CS1['chamber'][1], 'Florida Chamber') + '.'),
        ('%5', '2027\'den itibaren homestead olmayan mülklerde yıllık değer artış sınırı', 'Yatırım, kiralık ve tatil evlerinde vergi değerinin yıllık artış sınırı 1 Ocak 2027\'den itibaren %10\'dan %5\'e iner (okul vergileri hariç). Kaynak: ' + link(CS1['chamber'][1], 'Florida Chamber') + ' (Aralık 2026).'),
        ('%2,7', 'Homestead evlerde 2026 değer artış sınırı (Save Our Homes)', 'Homestead evlerin vergi değeri her yıl %3 ile enflasyonun (TÜFE) düşük olanından fazla artamaz; bu sınır 2025\'te %2,9, 2026\'da %2,7\'dir. Kaynak: ' + link(CS1['soh'][1], 'Florida DOR') + ' (Ocak 2026).'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            'Florida\'da emlak vergisi (property tax) her yıl, ilçe emlak değerleme ofisinin (Property Appraiser) belirlediği vergiye esas değer üzerinden, mülkün bulunduğu ilçe, belediye, okul bölgesi ve diğer kurumların oranlarıyla (millage) hesaplanır. Aynı fiyattaki iki dairenin vergisi; bulunduğu belediyeye, muafiyet alıp almadığına ve ne zaman satın alındığına göre çok farklı olabilir.',
            'Kasım 2026 seçiminde kabul edilen <strong>Amendment 3</strong>, 1 Ocak 2027\'den itibaren iki şeyi değiştirir: Florida\'da sürekli oturulan evlerde (homestead) muafiyeti büyük ölçüde artırır ve homestead olmayan mülklerde (yatırım, kiralık, tatil evi) yıllık vergi değeri artış sınırını %10\'dan %5\'e düşürür. 2026 vergi faturaları değişmez.',
            'Türkiye\'de yaşayıp Miami\'de yatırım veya tatil amaçlı mülk alan biri için homestead muafiyeti genellikle söz konusu değildir; bu alıcıyı en çok ilgilendiren değişiklik %5 sınırıdır. Miami\'ye taşınıp evinde oturacak biri için ise yeni muafiyet tutarları ve yeni gelenlere uygulanan beş yıllık kural önemlidir.',
        ], ['ns13', 'chamber']),
        ('02', 'Vergi nasıl hesaplanır?', [
            '<strong>1. Piyasa değeri (just value):</strong> Emlak değerleme ofisi her yıl 1 Ocak itibarıyla mülkün piyasa değerini belirler.',
            '<strong>2. Vergiye esas değer (assessed value):</strong> Homestead evlerde Save Our Homes, diğer mülklerde yıllık artış sınırı nedeniyle piyasa değerinin altında kalabilir.',
            '<strong>3. Muafiyetler:</strong> Vergiye esas değerden düşülür; kalan tutar vergilendirilebilir değerdir (taxable value).',
            '<strong>4. Oranlar (millage):</strong> 1 mill, her $1.000 vergilendirilebilir değer için $1 demektir. İlçe, belediye, okul kurulu, su yönetimi ve diğer kurumların oranları toplanır.',
            '<strong>Örnek (yalnız iki kalem):</strong> Miami-Dade Emlak Değerleme Ofisi\'nin 2026 önerilen oran karşılaştırmasına göre okul kurulu oranlarının toplamı 6,6230 mill, ilçe geneli işletme oranı 4,5740 mill\'dir. Vergilendirilebilir değeri $500.000 olan bir dairede bu iki kalem tek başına $3.311,50 (okul) ve $2.287 (ilçe geneli) eder. Bunlara belediye (örneğin City of Miami işletme oranı 7,1080 mill), özel bölge ve borç servisi kalemleri eklenir. Toplam oran bölgeye göre değiştiği için kesin tutarı satın almadan önce ilgili mülkün son vergi faturasından ve değerleme ofisinin tahmin aracından kontrol edin.',
        ], ['mdmill']),
        ('03', 'Satın alınca vergi neden değişir?', [
            'İlan sayfasında görünen vergi, satıcının ödediği vergidir. Satıcının yıllardır homestead muafiyeti veya artış sınırı varsa bu tutar sizin ödeyeceğinizden çok düşük olabilir.',
            'Homestead olmayan mülklerde yıllık artış sınırı, mülkün sahibi veya kontrolü değiştiğinde (satış, tapu devri ya da mülkün sahibi olan şirketin kontrolünün veya %50\'den fazlasının devri) sıfırlanır; mülk, değişikliği izleyen 1 Ocak\'ta piyasa değeri üzerinden yeniden değerlenir. Homestead evlerde de satışla Save Our Homes avantajı yeni sahibe geçmez.',
            'Bu yüzden bütçe yaparken satıcının faturasını değil, satın alma bedeline yakın bir değer üzerinden hesaplanmış tahmini vergiyi esas alın. Net getiri hesabı için <a href="/yatirim/">yatırım hesaplayıcısını</a> kullanabilirsiniz.',
        ], ['mdcap']),
        ('04', 'Homestead muafiyeti: kimler yararlanabilir?', [
            '<strong>Şartlar:</strong> Miami-Dade Emlak Değerleme Ofisi\'ne göre başvuru sahibinin 1 Ocak itibarıyla mülkün sahibi olması, evi sürekli konutu olarak kullanması, ABD vatandaşı veya ABD daimi oturum (green card) sahibi olması ve Florida\'da yerleşik olması gerekir. Sürekli ikamet; ehliyet, seçmen kaydı, araç kaydı ve federal vergi beyannamesindeki adresle değerlendirilir.',
            '<strong>Başvuru:</strong> DR-501 formuyla, ilgili yılın 1 Mart\'ına kadar ilçe emlak değerleme ofisine yapılır; Miami-Dade\'de çevrimiçi başvuru mümkündür.',
            '<strong>Bugünkü tutar (2026):</strong> İlk $25.000 tüm vergilerden muaftır; $50.000\'ı aşan değer için okul vergileri dışında $25.000\'a kadar ek muafiyet uygulanır (bu ek tutar enflasyona göre güncellenir).',
            '<strong>Save Our Homes:</strong> Homestead evin vergiye esas değeri her yıl %3 ile TÜFE değişiminin düşük olanından fazla artamaz (2026: %2,7). Yeni bir homestead\'e geçerken biriken farkın $500.000\'a kadarki kısmı, üç değerlendirme yılı içinde yeni eve taşınabilir (portability); bunun için ayrıca başvurmak gerekir.',
            'Türkiye\'de yaşayan ve ABD\'de daimi oturumu olmayan alıcılar homestead muafiyetinden yararlanamaz. Bu alıcılar için asıl önemli olan, aşağıda anlatılan homestead olmayan mülklere ilişkin kurallardır.',
        ], ['mdreq', 'mdfaq', 'pt113', 'soh', 'mdport']),
        ('05', 'Amendment 3: 2027\'de ne değişiyor?', [
            '<strong>Homestead muafiyeti (okul dışı vergiler):</strong> 2027 vergi yılında $150.000\'a, 2028\'de $250.000\'a çıkar; 2029\'dan itibaren enflasyona göre güncellenir. Okul vergilerinde $25.000\'lık muafiyet aynen devam eder.',
            '<strong>Homestead olmayan mülkler:</strong> Kiralık daireler, tatil evleri, apartmanlar ve ticari mülklerde yıllık vergi değeri artış sınırı 1 Ocak 2027\'den itibaren %10\'dan %5\'e iner. Florida Chamber\'ın açıklamalarına göre bu sınır okul vergilerini kapsamaz. Sahip değişikliğinde sınırın sıfırlanması kuralı yerinde kalır; yani bu değişiklik, mülkü elinde tutan sahiplere sonraki yıllarda daha öngörülebilir bir vergi artışı sağlar.',
            '<strong>Yeni gelenler için beş yıl kuralı:</strong> 31 Aralık 2026 itibarıyla Florida\'da yerleşik olmayan kişiler başlangıçta mevcut muafiyetten yararlanır; artırılmış muafiyet beşinci yıllarından itibaren uygulanır (ABD Anayasası\'nın izin verdiği ölçüde). İlçeler ve belediyeler bu süreyi üçte iki oyla kısaltabilir. 2027\'de Miami\'ye taşınıp ev alacak biri için bu kural bütçeyi doğrudan etkiler.',
            '<strong>Belirsiz kalanlar:</strong> Yasama meclisinin 2027 döneminde bir uygulama yasası çıkarması bekleniyor; yerel yönetimlerin muafiyeti daha da artırma usulü ve kalan homestead vergilerinin kaldırılma takvimi bu yasayla belirlenecek. Ayrıntılar netleştikçe bu rehber güncellenecektir.',
        ], ['chamber', 'ns13']),
        ('06', 'Homestead evinizi kiraya verirseniz', [
            'Miami-Dade Emlak Değerleme Ofisi\'ne göre homestead evin tamamını veya büyük bölümünü art arda iki takvim yılında, her yıl 30 günden fazla kiraya vermek, muafiyetin terk edilmiş sayılmasına yol açar. 1 Ocak\'ta kirada olan bir ev o yıl muafiyet alamaz ve Save Our Homes sınırını kaybeder.',
            'Kiralamanın bildirilmemesi halinde geçmiş yıllara ait muafiyet ve sınır avantajı, %50 ceza ve yıllık %15 faizle birlikte ipotek (lien) yoluyla geri istenebilir. Evinizi kiraya vermeyi düşünüyorsanız önceden değerleme ofisine danışın.',
        ], ['mdrent']),
        ('07', 'Fatura ne zaman gelir, ne zaman ödenir?', [
            'Miami-Dade Vergi Tahsildarlığı\'na göre yıllık emlak vergisi 1 Kasım\'dan itibaren ödenebilir. Erken ödemede indirim uygulanır: Kasım\'da %4, Aralık\'ta %3, Ocak\'ta %2, Şubat\'ta %1. Mart\'ta indirimsiz tutar ödenir; vergi 1 Nisan\'da gecikmiş sayılır ve en az %3 faiz ile ilan ve ek ücretler eklenir. Ödenmeyen vergiler için en geç 1 Haziran\'da vergi sertifikası satışı yapılır.',
            'Yani 2026 vergi faturasını Aralık ayı içinde ödeyen bir sahip %3 indirimden yararlanır. Yurt dışında yaşıyorsanız faturaların e-postayla gelmesini ve çevrimiçi ödemeyi ayarlamak gecikme riskini azaltır. Taksitle ödeme planı da vardır; başvurusu ayrıca yapılır.',
            'Krediyle aldığınız bir mülkte vergi çoğu zaman banka tarafından aylık taksitle birlikte toplanıp (escrow) ödenir. Broward ve Palm Beach\'te takvim benzerdir; kendi ilçenizin vergi tahsildarlığı sayfasından teyit edin.',
        ], ['mdtc']),
        ('08', 'Satın almadan önce kontrol listesi', [
            '1. Mülkün son vergi faturası ve satıcının muafiyetleri: Fatura satıcının durumunu gösterir, sizinkini değil.',
            '2. Satın alma bedeline göre tahmini vergi: Değerleme ofisinin tahmin aracıyla veya bölgenin toplam oranıyla hesaplayın.',
            '3. Bina veya site aidatlarındaki özel aidatlar (special assessment) ve ilçenin özel vergi bölgeleri: Bunlar faturada ayrı satır olarak görünebilir.',
            '4. Homestead başvurusu: Taşınacaksanız 1 Ocak itibarıyla evde oturuyor olmanız ve 1 Mart\'a kadar başvurmanız gerekir.',
            '5. Kiralama planı: Kiraya verilecek bir mülkte vergi, sigorta ve aidatı düştükten sonra kalan net getiriyi hesaplayın.',
            'Bölgeleri vergi, aidat, sigorta ve sel bölgesi açısından mahalle raporlarında karşılaştırabilirsiniz; örneğin ' + hood('brickell', 'Brickell') + ', ' + hood('coral-gables', 'Coral Gables') + ', ' + hood('doral', 'Doral') + ', ' + hood('aventura', 'Aventura') + ', ' + hood('sunny-isles', 'Sunny Isles Beach') + ', ' + hood('key-biscayne', 'Key Biscayne') + ' ve ' + hood('fort-lauderdale', 'Fort Lauderdale') + '.',
        ], []),
    ]
    faq = [
        ('Miami\'de emlak vergisi ne kadar?', 'Tek bir oran yoktur. Vergi, ilçe emlak değerleme ofisinin belirlediği vergilendirilebilir değerin, mülkün bulunduğu ilçe, belediye, okul ve diğer kurumların oranlarının (millage) toplamıyla çarpılmasıyla bulunur. Örneğin Miami-Dade\'de 2026 önerilen oranlara göre yalnız okul kurulu toplamı 6,6230 mill, ilçe geneli işletme oranı 4,5740 mill\'dir; belediye ve diğer kalemler bunlara eklenir. Bu bilgi vergi tavsiyesi değildir.'),
        ('Amendment 3 nedir, ne zaman yürürlüğe giriyor?', 'Amendment 3, 3 Kasım 2026\'da yaklaşık %62 oyla kabul edilen Florida anayasa değişikliğidir. 1 Ocak 2027\'den itibaren homestead muafiyetini okul dışı vergilerde 2027\'de $150.000\'a, 2028\'de $250.000\'a çıkarır ve homestead olmayan mülklerde yıllık vergi değeri artış sınırını %10\'dan %5\'e düşürür. 2026 vergi faturaları değişmez.'),
        ('Yabancılar Florida\'da homestead muafiyeti alabilir mi?', 'Homestead muafiyeti için başvuru sahibinin 1 Ocak itibarıyla mülkün sahibi olması, evi sürekli konutu olarak kullanması, ABD vatandaşı veya daimi oturum sahibi olması ve Florida\'da yerleşik olması gerekir (Miami-Dade Property Appraiser). Türkiye\'de yaşayan ve ABD\'de daimi oturumu olmayan alıcılar bu muafiyetten yararlanamaz. Bu bilgi vergi tavsiyesi değildir.'),
        ('Yatırım amaçlı aldığım dairenin vergisi her yıl ne kadar artabilir?', 'Homestead olmayan mülklerde okul dışı vergilere esas değerin yıllık artışı 2026\'ya kadar %10 ile sınırlıdır; Amendment 3 ile bu sınır 1 Ocak 2027\'den itibaren %5\'e iner. Sınır, mülkün satışı veya kontrol değişikliğinden sonraki 1 Ocak\'ta sıfırlanır ve mülk piyasa değerinden yeniden değerlenir. Oranların (millage) değişmesi de vergiyi etkiler.'),
        ('Miami-Dade\'de emlak vergisi ne zaman ödenir?', 'Miami-Dade Vergi Tahsildarlığı\'na göre vergi 1 Kasım\'dan itibaren ödenebilir; Kasım\'da %4, Aralık\'ta %3, Ocak\'ta %2, Şubat\'ta %1 indirim uygulanır. 31 Mart\'a kadar cezasız ödenir, 1 Nisan\'da gecikmiş sayılır.'),
    ]
    return dict(
        slug='miami-emlak-vergisi-homestead', url=url, cs=CS1,
        title='Miami\'de Emlak Vergisi ve Homestead: Amendment 3 ile 2027\'de Ne Değişiyor? | Aleyna Bozoklar',
        desc='Miami\'de emlak vergisi nasıl hesaplanır, satın alınca neden değişir, homestead muafiyetinden kimler yararlanır ve Kasım 2026\'da kabul edilen Amendment 3 ile 2027\'de neler değişiyor (homestead $150.000, yatırım mülklerinde %5 sınırı); resmi kaynaklı.',
        og='Miami\'de emlak vergisi ve homestead: 2027\'de ne değişiyor?', headline='Miami\'de emlak vergisi ve homestead muafiyeti: hesaplama, satın alma sonrası değişim ve Amendment 3 ile 2027\'de gelen değişiklikler',
        crumb='Emlak vergisi ve homestead', tab='Emlak vergisi ve homestead',
        h1='<span class="ent"><span lang="en">Miami</span>\'de emlak vergisi ve <em>homestead</em></span>',
        lead='Emlak vergisi nasıl hesaplanır, satın aldıktan sonra neden artar, homestead muafiyetinden kimler yararlanır ve Kasım 2026\'da kabul edilen Amendment 3 ile 2027\'de ne değişir? Her kural resmi kaynağıyla.',
        date_iso='2026-12-14', date='14 Aralık 2026', stats=stats, sections=sections, faq=faq,
        sources=list(CS1.values()), cta=('/yatirim/', 'Net getiri hesaplayıcısı'), css=[], note=NOTE_TAX)


# ---------------------------------------------------------------- Rehber 2: milestone denetimi ve SIRS
CS2 = pick('fs553', 'hb913', 'dbpr', 'fs718503', 'hm2026')


def build_condo():
    url = BASE + '/rehberler/kondominyum-milestone-sirs/'
    stats = [
        ('30 yıl', 'Milestone denetiminin ilk yapılacağı bina yaşı', 'Üç veya daha fazla katlı kondominyum binaları, iskân tarihinden itibaren 30 yaşına girdikleri yılın 31 Aralık\'ına kadar, sonra her 10 yılda bir denetlenir; yerel yönetim bu yaşı 25\'e indirebilir. Kaynak: ' + link(CS2['fs553'][1], 'Fla. Stat. 553.899') + ' (2026).'),
        ('10 yıl', 'SIRS rezerv çalışmasının tekrarlanma sıklığı', 'Üç veya daha fazla katlı binalarda yapısal bütünlük rezerv çalışması (SIRS) en az 10 yılda bir yapılır; 1 Aralık 2024 ve sonrasında kabul edilen bütçelerde bu kalemler için rezervden feragat edilemez. Kaynak: ' + link(CS2['hb913'][1], 'Florida House, HB 913 analizi') + '.'),
        ('7 gün', 'İkinci el dairede belgeleri inceleme ve cayma süresi', 'İkinci el satışta alıcı, sözleşme ve güncel belgeleri teslim aldıktan sonra cumartesi, pazar ve resmi tatiller hariç 7 gün içinde yazılı bildirimle sözleşmeden cayabilir; geliştiriciden alımda bu süre 15 gündür. Kaynak: ' + link(CS2['fs718503'][1], 'Fla. Stat. 718.503') + ' (2026).'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            'Florida\'da 2021\'den sonra çıkarılan yasalarla, üç veya daha fazla katlı kondominyum binaları için iki yükümlülük getirildi: belirli yaşa gelen binaların yapısal denetimi (<strong>milestone inspection</strong>) ve binanın ana yapı unsurlarının onarım ve yenileme maliyetini önceden planlayan <strong>yapısal bütünlük rezerv çalışması</strong> (structural integrity reserve study, SIRS).',
            'Bu iki belge, bir dairenin bugünkü fiyatı kadar, önümüzdeki yıllardaki aidatını ve olası özel aidatları (special assessment) da gösterir. Satın alma kararından önce okunması gereken en önemli belgeler arasındadır; ikinci el satışlarda satıcının bunları alıcıya vermesi yasal zorunluluktur.',
        ], []),
        ('02', 'Milestone denetimi nedir?', [
            '<strong>Hangi binalar:</strong> Tamamen veya kısmen kondominyum ya da kooperatif olan, üç veya daha fazla yaşanabilir katlı binalar. Üç veya daha az katlı tek aileli ve dört aileye kadar konutlar kapsam dışıdır.',
            '<strong>Ne zaman:</strong> Bina, iskân belgesi tarihine göre 30 yaşına girdiği yılın 31 Aralık\'ına kadar ve sonrasında her 10 yılda bir denetlenir. Yerel yönetim, örneğin tuzlu suya yakınlık gibi nedenlerle bu yaşı 25\'e indirebilir.',
            '<strong>Aşama 1:</strong> Lisanslı bir mimar veya mühendisin görsel incelemesidir; yerel yönetimin yazılı bildiriminden sonra 180 gün içinde tamamlanır.',
            '<strong>Aşama 2:</strong> Yalnızca birinci aşamada ciddi yapısal bozulma bulunursa yapılır; daha ayrıntılı inceleme ve onarım planı içerir. Onarımlara, aşama 2 raporunun yerel yönetime ulaşmasından itibaren en geç 365 gün içinde başlanmalıdır.',
            '<strong>Malikler ne alır:</strong> Dernek, raporu aldıktan sonra 45 gün içinde denetçinin özetini tüm maliklere iletir, binada görünür bir yere asar ve web sitesi tutmakla yükümlüyse raporu ve özeti orada yayımlar.',
        ], ['fs553']),
        ('03', 'SIRS nedir?', [
            '<strong>Kapsam:</strong> Çatı; taşıyıcı duvarlar dahil yapı; yangın yalıtımı ve yangından korunma sistemleri; sıhhi tesisat; elektrik; su yalıtımı ve dış cephe boyası; pencereler ve dış kapılar. HB 913 ile bu unsurları etkileyen diğer kalemler için eşik $10.000\'dan $25.000\'a (veya enflasyona göre daha yüksek tutara) çıkarıldı.',
            '<strong>Sıklık ve rezerv:</strong> Üç veya daha fazla katlı binalarda en az 10 yılda bir yapılır. 1 Aralık 2024 ve sonrasında kabul edilen bütçelerde, malik kontrolündeki dernekler SIRS kalemleri için rezervden feragat edemez veya rezervi eksik ayıramaz.',
            '<strong>Takvim:</strong> HB 913, 1 Temmuz 2022\'de var olan dernekler için ilk SIRS\'in son tarihini 31 Aralık 2025\'e uzattı. DBPR\'ın takvimine göre milestone denetimini 31 Aralık 2026\'ya kadar tamamlaması gereken dernekler SIRS\'i bu denetimle birlikte, en geç 31 Aralık 2026\'ya kadar yapabilir.',
            '<strong>Esneklik:</strong> 31 Aralık 2028\'e kadar kabul edilen bütçelerde, son iki takvim yılında milestone denetimini tamamlamış bir dernek, toplam oy hakkının çoğunluğunun onayıyla rezerv katkılarını en fazla art arda iki yıllık bütçe için durdurabilir veya azaltabilir; katkılar yeniden başlamadan önce yeni bir SIRS gerekir. Rezervler normal aidat, özel aidat, kredi hattı veya kredi ile fonlanabilir.',
        ], ['hb913', 'dbpr']),
        ('04', 'Alıcı için ne anlama gelir?', [
            '<strong>Aidat:</strong> Rezervden feragat imkânının kalkmasıyla birçok binada aylık aidatlar yeniden hesaplandı. Bütçedeki rezerv satırı, SIRS\'in önerdiği tutarla karşılaştırılmalıdır.',
            '<strong>Özel aidat:</strong> Denetimde onarım çıkan binalarda dernek, maliklerden tek seferlik veya taksitli özel aidat isteyebilir. Satış sözleşmesinde, kapanıştan önce kararlaştırılmış özel aidatların kim tarafından ödeneceğini netleştirin.',
            '<strong>Kredi:</strong> Bankalar bina belgelerini de inceler. Ciddi onarım ihtiyacı veya finanse edilmemiş büyük onarımlar, o binada kredi bulmayı zorlaştırabilir; teklif vermeden önce bankanıza binanın adını sorun.',
            '<strong>Yeni projeler:</strong> Yeni binalar ilk milestone denetimine yıllar sonra girer; ancak SIRS ve rezerv kuralları dernek maliklere devredildikten sonra onlar için de geçerlidir. Geliştiriciden alımda belgeleri inceleme ve cayma süresi 15 gündür. Proje listesi için <a href="/yeni-projeler/">yeni projeler sayfasına</a> bakabilirsiniz.',
        ], ['hb913']),
        ('05', 'Satıcı hangi belgeleri vermek zorunda?', [
            'Fla. Stat. 718.503\'e göre ikinci el satışta satıcı, masrafı kendisine ait olmak üzere alıcıya şunları verir: kondominyum beyannamesi (declaration), şirket ana sözleşmesi, iç yönetmelik ve kurallar, yıllık mali tablo ve yıllık bütçe, varsa milestone denetimi özeti, en son SIRS (veya yapılmadığına dair beyan), 1 Temmuz 2023 ve sonrasında yapılmışsa devir (turnover) denetim raporu ve "Sık Sorulan Sorular ve Cevaplar" belgesi.',
            'Sözleşme, alıcının belgeleri imzadan en az 7 gün (hafta sonu ve tatiller hariç) önce aldığını teyit eden ya da belgelerin tesliminden sonra 7 gün içinde yazılı bildirimle cayma hakkı tanıyan bir madde içermelidir. 31 Aralık 2024\'ten sonra yapılan sözleşmelerde milestone, devir denetimi ve SIRS beyanları da yer alır. Yasaya uymayan bir sözleşme, kapanıştan önce alıcı tarafından feshedilebilir.',
            '1 Ocak 2026\'dan itibaren 25 veya daha fazla daireli kondominyumları yöneten dernekler belirli belgeleri bir web sitesinde veya mobil uygulamada maliklere açmak zorundadır; teklif öncesinde bu belgelere satıcı üzerinden ulaşmak çoğu zaman mümkündür.',
        ], ['fs718503', 'dbpr']),
        ('06', '2026 yasama döneminde değişiklik oldu mu?', [
            'Florida yasama meclisinin 2026 döneminde kondominyum yönetimine ilişkin kapsamlı bir yasa çıkmadı; milestone denetimi, SIRS, rezerv ve alıcıya açıklama kurallarında esasa ilişkin bir değişiklik yapılmadı. Bu nedenle 2025\'te çıkan HB 913 (ch. 2025-175) ile belirlenen kurallar geçerliliğini koruyor. Kurallar her yıl değişebileceği için teklif aşamasında güncel durumu avukatınızla teyit edin.',
        ], ['hm2026', 'hb913']),
        ('07', 'Teklif vermeden önce kontrol listesi', [
            '1. Binanın iskân yılı: 30 (veya yerel kurala göre 25) yaşına ne zaman giriyor, milestone denetimi yapıldı mı, aşama 2 gerekti mi?',
            '2. En son SIRS: hangi tarihte, hangi kalemler için ne kadar rezerv öneriyor; bütçe bu tutarı karşılıyor mu?',
            '3. Kararlaştırılmış veya gündemdeki özel aidatlar ve onarım takvimi; yönetim kurulu toplantı tutanakları.',
            '4. Rezerv katkıları durdurulmuş veya azaltılmış mı; kredi hattı veya kredi kullanılmış mı?',
            '5. Binanın kredi açısından uygunluğu: banka anket formu (condo questionnaire) ve bina sigortası.',
            '6. Sözleşmedeki 7 günlük (geliştiriciden alımda 15 günlük) inceleme süresinin ne zaman başladığı.',
            'Eski kıyı binalarının yoğun olduğu bölgeleri mahalle raporlarında aidat, sigorta ve sel bölgesi açısından karşılaştırabilirsiniz; örneğin ' + hood('sunny-isles', 'Sunny Isles Beach') + ', ' + hood('bal-harbour', 'Bal Harbour') + ', ' + hood('surfside', 'Surfside') + ', ' + hood('mid-beach', 'Mid-Beach') + ', ' + hood('north-beach', 'North Beach') + ', ' + hood('brickell', 'Brickell') + ', ' + hood('aventura', 'Aventura') + ' ve ' + hood('hallandale', 'Hallandale Beach') + '.',
        ], []),
    ]
    faq = [
        ('Florida\'da milestone denetimi hangi binalar için zorunlu?', 'Tamamen veya kısmen kondominyum ya da kooperatif olan, üç veya daha fazla yaşanabilir katlı binalar için zorunludur. Bina 30 yaşına girdiği yılın 31 Aralık\'ına kadar, sonra her 10 yılda bir denetlenir; yerel yönetim bu yaşı 25\'e indirebilir (Fla. Stat. 553.899, 2026).'),
        ('SIRS (structural integrity reserve study) nedir?', 'Üç veya daha fazla katlı kondominyum binalarında çatı, yapı, yangın yalıtımı, tesisat, elektrik, su yalıtımı, pencere ve dış kapılar gibi ana unsurların onarım ve yenileme maliyetini planlayan, en az 10 yılda bir yapılan rezerv çalışmasıdır. 1 Aralık 2024 ve sonrasında kabul edilen bütçelerde bu kalemler için rezervden feragat edilemez (Florida House, HB 913 analizi).'),
        ('İkinci el daire alırken satıcı SIRS raporunu vermek zorunda mı?', 'Evet. Fla. Stat. 718.503\'e göre satıcı, masrafı kendisine ait olmak üzere en son SIRS\'i (veya yapılmadığına dair beyanı), varsa milestone denetimi özetini, bütçeyi, mali tabloyu ve diğer bina belgelerini alıcıya verir. Alıcı belgeleri aldıktan sonra hafta sonu ve tatiller hariç 7 gün içinde yazılı bildirimle sözleşmeden cayabilir. Bu bilgi hukuk tavsiyesi değildir.'),
        ('SIRS son tarihi ne zaman?', 'HB 913, 1 Temmuz 2022\'de var olan malik kontrolündeki dernekler için ilk SIRS\'in son tarihini 31 Aralık 2025\'e uzattı. DBPR\'ın takvimine göre milestone denetimini 31 Aralık 2026\'ya kadar tamamlaması gereken dernekler SIRS\'i bu denetimle birlikte en geç 31 Aralık 2026\'ya kadar yapabilir.'),
        ('2026\'da kondominyum yasalarında değişiklik oldu mu?', '2026 yasama döneminde milestone denetimi, SIRS, rezerv ve alıcıya açıklama kurallarında esasa ilişkin bir değişiklik yapılmadı; 2025\'te çıkan HB 913 (ch. 2025-175) kuralları geçerlidir. Güncel durumu teklif aşamasında bir Florida avukatıyla teyit edin.'),
    ]
    return dict(
        slug='kondominyum-milestone-sirs', url=url, cs=CS2,
        title='Miami\'de Daire Alırken Milestone Denetimi ve SIRS: Alıcı Rehberi (2026) | Aleyna Bozoklar',
        desc='Florida\'da kondominyum binalarında milestone denetimi (30 yıl, her 10 yılda bir) ve SIRS rezerv çalışması nedir, aidatı ve özel aidatları nasıl etkiler, satıcı hangi belgeleri vermek zorundadır ve teklif öncesi neler kontrol edilmelidir; resmi kaynaklı.',
        og='Daire alırken milestone denetimi ve SIRS', headline='Miami\'de daire alırken milestone denetimi ve SIRS: Florida kondominyum kuralları, alıcıya verilen belgeler ve teklif öncesi kontrol listesi (2026)',
        crumb='Milestone denetimi ve SIRS', tab='Milestone ve SIRS',
        h1='Daire alırken <em>milestone denetimi ve SIRS</em>',
        lead='Florida\'da kondominyum binalarının yapısal denetimi ve rezerv çalışması neyi kapsar, aidatları ve özel aidatları nasıl etkiler, ikinci el satışta hangi belgeler alıcıya verilir ve teklif öncesi neler kontrol edilmelidir? Her kural resmi kaynağıyla.',
        date_iso='2026-12-14', date='14 Aralık 2026', stats=stats, sections=sections, faq=faq,
        sources=list(CS2.values()), cta=('/mahalle-raporlari/', 'Mahalle raporlarını inceleyin'), css=[], note=NOTE_CONDO)


GUIDES = [build_tax, build_condo]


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
