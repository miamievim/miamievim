# -*- coding: utf-8 -*-
"""Haftalık rehber sayfaları (30 Kasım 2026 haftası): yabancı olarak Miami'de ev almak; proje aşamasından daire almak.

Şablon: rehberler/index.html, düzen: neden-miami. Her rakam kaynağı ve tarihiyle burada tutulur.
Kullanım: python3 tools/build_guides_2026_11_30.py
"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
BASE = 'https://miamievim.com'
NOTE_BUY = 'Bu sayfa genel bilgilendirme amaçlıdır; hukuk, vergi veya finansman tavsiyesi değildir. Yasalar, vergi oranları ve uygulamalar değişebilir; satın alma, mülkiyet yapısı ve vergi kararları için bir Florida avukatına ve uluslararası vergi konusunda deneyimli bir vergi danışmanına başvurun.'
NOTE_PRE = 'Bu sayfa genel bilgilendirme amaçlıdır; hukuk, vergi, yatırım veya finansman tavsiyesi değildir. Ödeme planları ve teslim tarihleri geliştiricinin beyanıdır ve değişebilir. Bir geliştirici sözleşmesini imzalamadan önce bir Florida avukatına inceletin.'


def link(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{E(t)}</a>'


def hood(i, name):
    return f'<a href="/mahalle-raporlari/{i}/">{E(name)}</a>'


# Ortak kaynaklar (Kasım 2026 erişimi)
S = {
    'sb264': ('Florida Senate: CS/CS/SB 264 (2023) Interests of Foreign Countries, bill summary (Chapter 2023-33)', 'https://flsenate.gov/Committees/BillSummaries/2023/html/264'),
    'fdor_ds': ('Florida Department of Revenue: GT-800014, Documentary Stamp Tax (R. 12/17)', 'https://floridarevenue.com/forms_library/current/gt800014.pdf'),
    'fdor_tut': ('Florida Department of Revenue: Documentary Stamp Tax Overview', 'https://floridarevenue.com/taxes/tutorial/tutorial_docs/docStampTaxOverview.pdf'),
    'firpta_ex': ('IRS: Exceptions from FIRPTA withholding (15 Temmuz 2026 güncellemesi)', 'https://www.irs.gov/individuals/international-taxpayers/exceptions-from-firpta-withholding'),
    'cfr1445': ('26 CFR 1.1445-1: FIRPTA kesinti oranları (Cornell LII)', 'https://www.law.cornell.edu/cfr/text/26/1.1445-1'),
    'irs': ('IRS: Nonresident aliens, real property located in the U.S. (23 Temmuz 2026 güncellemesi)', 'https://www.irs.gov/individuals/international-taxpayers/nonresident-aliens-real-property-located-in-the-u-s'),
    'pto': ('Florida Department of Revenue: PTO Bulletin 26-21, Constitutional Amendment 3 (5 Kasım 2026)', 'https://floridarevenue.com/property/Documents/PTO_BUL_26-21.pdf'),
    'fincen': ('Gibson Dunn: FinCEN\'s Residential Real Estate Reporting Rule Vacated Nationwide (1 Nisan 2026, 15 Nisan 2026 güncellemesi)', 'https://www.gibsondunn.com/fincen-residential-real-estate-reporting-rule-vacated-nationwide/'),
    'fs503': ('Florida Statutes 718.503: Developer disclosure prior to sale (2026 sürümü)', 'https://www.flsenate.gov/Laws/Statutes/2026/718.503'),
    'fs202': ('Florida Statutes 718.202: Sales or reservation deposits prior to closing (2026 sürümü)', 'https://m.flsenate.gov/Statutes/718.202'),
    'cervera': ('Cervera Real Estate: Development Market Study, Q3 2026 (Haziran 2026); miamievim.com yeni projeler sayfası', 'https://miamievim.com/yeni-projeler/'),
}


def pick(*keys):
    return {k: S[k] for k in keys}


# ---------------------------------------------------------------- Rehber 1: yabancı olarak ev almak
CS1 = pick('sb264', 'fdor_ds', 'fdor_tut', 'firpta_ex', 'cfr1445', 'irs', 'pto', 'fincen')


def build_foreign():
    url = BASE + '/rehberler/yabanci-olarak-ev-almak/'
    stats = [
        ('7 ülke', 'Florida\'nın kısıtlama listesi', 'Florida\'nın 2023 tarihli SB 264 yasası yalnızca yedi "endişe duyulan ülke" ile bağlantılı alıcılara kısıtlama getirir: Çin, Rusya, İran, Kuzey Kore, Küba, Venezuela (Maduro rejimi) ve Suriye. Türkiye listede yoktur. Kaynak: ' + link(CS1['sb264'][1], 'Florida Senate') + '.'),
        ('$0,70', 'Tapu damga vergisi (her $100 için)', 'Florida\'da tapu devrinde her $100 için $0,70 damga vergisi ödenir. Miami-Dade\'de oran $0,60; müstakil ev dışındaki mülklerde (örneğin daire) buna her $100 için $0,45 ek vergi eklenir. Kaynak: ' + link(CS1['fdor_ds'][1], 'Florida DOR, GT-800014') + '.'),
        ('%15', 'Satışta FIRPTA kesintisi', 'Satıcı yabancıysa alıcı, satış bedelinin genellikle %15\'ini keserek IRS\'e yatırır; alıcının oturacağı $300.000 ve altındaki konutlarda kesinti gerekmez, $1.000.000\'a kadar olanlarda oran %10\'dur. Kaynak: ' + link(CS1['cfr1445'][1], '26 CFR 1.1445-1') + ', ' + link(CS1['firpta_ex'][1], 'IRS') + ' (Temmuz 2026).'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            'Evet: ABD vatandaşı, yeşil kart sahibi veya ABD\'de yaşayan biri olmanız gerekmeden Miami\'de ev veya daire satın alabilirsiniz. Türk vatandaşları, Florida\'nın yabancı alıcılara getirdiği kısıtlamaların kapsamında değildir.',
            'Süreç ABD\'li bir alıcının süreciyle büyük ölçüde aynıdır: teklif, sözleşme ve emanet depozitosu, inceleme süresi, tapu araştırması ve kapanış. Farklar finansmanda (yabancılara özel kredi şartları), vergilerde (kira gelirinin vergilendirilmesi, satışta FIRPTA kesintisi) ve mülkiyet yapısının seçiminde ortaya çıkar. Bunları satın almadan önce planlamak, sonradan düzeltmeye çalışmaktan çok daha kolaydır.',
            '<strong>Önemli:</strong> ABD\'de mülk satın almak tek başına vize, oturma izni veya yeşil kart hakkı vermez. Vize konusunu bir göçmenlik avukatıyla ayrıca değerlendirin.',
        ], []),
        ('02', 'Kimler kısıtlamaya tabi? Florida SB 264', [
            'Florida\'nın 1 Temmuz 2023\'te yürürlüğe giren SB 264 yasası (Chapter 2023-33), yedi "endişe duyulan yabancı ülke" ile bağlantılı kişi ve kuruluşların ("foreign principal") tarım arazisi almasını ve askeri tesislere veya kritik altyapıya 10 mil mesafedeki mülklerde hak edinmesini yasaklar. Çin hükümeti, Çin Komünist Partisi, Çin şirketleri ve ABD vatandaşı veya daimi oturum sahibi olmadan Çin\'de ikamet eden kişiler için kısıtlama daha geniştir.',
            'Listede yer alan ülkeler Çin, Rusya, İran, Kuzey Kore, Küba, Venezuela\'nın Maduro rejimi ve Suriye\'dir. Türkiye bu listede yoktur; dolayısıyla Türk vatandaşları Florida\'da konut ve ticari mülk alırken bu yasanın kısıtlamalarına tabi değildir. Birden fazla vatandaşlığınız varsa veya alımı başka bir ülkede kurulu bir şirketle yapacaksanız durumu avukatınıza teyit ettirin.',
        ], ['sb264']),
        ('03', 'Adım adım satın alma süreci', [
            '<strong>1. Bütçe ve finansman.</strong> Nakit mi, kredi mi? Bazı ABD bankaları yabancı uyruklulara özel (foreign national) konut kredisi verir; bu krediler genellikle ABD\'de yaşayan alıcılara göre daha yüksek peşinat ister ve şartlar bankaya göre değişir. Krediyle alacaksanız teklif vermeden önce bankadan ön onay (pre-approval) alın. Nakit alımda paranın kaynağını gösteren banka belgeleri istenir.',
            '<strong>2. Mahalle ve bina seçimi.</strong> Fiyat, aidat, sigorta, sel bölgesi ve ulaşım mahalleden mahalleye çok değişir. Bunları <a href="/mahalle-raporlari/">mahalle raporlarında</a> kaynaklarıyla karşılaştırabilirsiniz. Dairelerde binanın kiralama kuralları ve mali durumu da seçimin parçasıdır.',
            '<strong>3. Teklif ve sözleşme.</strong> Teklif yazılı bir satış sözleşmesiyle verilir; fiyat, emanet depozitosu, inceleme süresi, finansman şartı ve kapanış tarihi bu sözleşmede yer alır. Kabul edilen teklifte depozito bir emanet hesabına (escrow) yatırılır; para satıcıya değil, tapu şirketine veya avukata gider.',
            '<strong>4. İnceleme süresi.</strong> Sözleşmedeki süre içinde ekspertiz (home inspection), sigorta teklifi, sel bölgesi kontrolü ve dairelerde kondominyum derneğinin belgeleri (bütçe, aidat, özel aidatlar, kiralama kuralları, bina denetimleri) incelenir. Sorun çıkarsa sözleşmenin şartlarına göre yeniden pazarlık yapılabilir veya sözleşmeden çekilinebilir.',
            '<strong>5. Tapu araştırması ve tapu sigortası.</strong> Tapu şirketi veya avukat mülk üzerinde ipotek, haciz veya ödenmemiş vergi olup olmadığını araştırır; alıcı adına tapu sigortası (owner\'s title insurance) düzenlenir.',
            '<strong>6. Kapanış.</strong> Belgeler imzalanır, kalan bedel havale edilir ve tapu ilçe kayıtlarına tescil edilir. Kapanış Türkiye\'den uzaktan yapılabilir; yurt dışında imzalanan belgeler için noter onayı ve apostil gerekebilir. Havale talimatlarını yalnızca tapu şirketini bildiğiniz bir numaradan arayarak teyit edin: e-postayla gelen "hesap numarası değişti" mesajları yaygın bir dolandırıcılık yöntemidir.',
        ], []),
        ('04', 'Kapanış masrafları: tapu damga vergisi', [
            'Florida\'da tapu devrinde belge damga vergisi (documentary stamp tax) ödenir: her $100 (veya kesri) için $0,70. Miami-Dade\'de oran her $100 için $0,60\'tır; devredilen mülk yalnızca müstakil bir ev değilse (örneğin bir kondominyum dairesi) buna her $100 için $0,45 ek vergi (surtax) eklenir.',
            'Kredi kullanıyorsanız ipotek üzerinden de her $100 borç için $0,35 damga vergisi ödenir. Bunlara tapu sigortası, kayıt ücretleri, avukat veya kapanış ücretleri ve kredide bankanın masrafları eklenir. Hangi masrafı alıcının, hangisini satıcının ödeyeceği sözleşmede yazar; teklif aşamasında tahmini kapanış masrafları dökümünü isteyin.',
        ], ['fdor_ds', 'fdor_tut']),
        ('05', 'Mülkü kimin adına alacaksınız?', [
            'Mülk şahsınız adına, bir ABD şirketi (LLC) üzerinden veya bir trust aracılığıyla alınabilir. Seçim; kira gelirinin vergilendirilmesini, ileride satıştaki vergileri, mirasçılara geçişi ve ABD veraset vergisini etkiler. ABD\'de yerleşik olmayan yabancıların ABD\'deki mülkleri için veraset vergisi kuralları ABD vatandaşlarından farklı ve genellikle daha ağırdır. Bu kararı imzadan önce bir vergi danışmanı ve avukatla verin; kapanıştan sonra yapıyı değiştirmek ek vergi ve masraf doğurabilir.',
            'Bir şirket veya trust adına, kredisiz (nakit) yapılan konut alımları için FinCEN\'in 2024\'te çıkardığı bildirim kuralı, bir federal mahkemenin 19 Mart 2026 tarihli kararıyla (Flowers Title Companies v. Bessent, Doğu Teksas) ülke genelinde iptal edilmiştir; kaynağın yayın tarihi itibarıyla bu bildirimlerin yapılması gerekmiyordu. Karar temyiz edilebileceği için kapanıştan önce tapu şirketine güncel durumu sorun.',
        ], ['fincen']),
        ('06', 'Mülk sahibi olduktan sonra: vergiler', [
            '<strong>Emlak vergisi:</strong> Her yıl ödenir ve mülkün ilçe tarafından belirlenen vergi değerine göre hesaplanır. Florida\'nın oturum muafiyeti (homestead), mülkü Florida\'daki daimi ikametgâhı yapan kişiler içindir; yurt dışında yaşayan bir alıcı bundan yararlanamaz. Homestead olmayan mülklerde vergi değerinin yıllık artış sınırı, 3 Kasım 2026\'da kabul edilen Amendment 3 ile 2027 vergi listesinden itibaren %10\'dan %5\'e iniyor. Satın aldığınızda vergi değeri yeniden belirlenir; satıcının ödediği vergi size rehber olmaz.',
            '<strong>Kira geliri:</strong> Florida\'da eyalet gelir vergisi yoktur, ancak federal vergi vardır. IRS\'e göre ABD\'de yerleşik olmayan yabancıların kira geliri, bir ticari faaliyetle bağlantılı değilse brüt tutar üzerinden %30 (veya vergi anlaşmasındaki daha düşük oran) ile vergilenir. IRC 871(d) seçimi yapılırsa giderler düşülür ve net gelir kademeli oranlarla vergilenir; bu durumda her yıl 1040-NR beyannamesi verilir.',
            '<strong>Vergi numarası:</strong> ABD sosyal güvenlik numarası olmayan yabancılar, beyanname vermek için IRS\'ten bireysel vergi kimlik numarası (ITIN) alır; başvuru W-7 formuyla yapılır.',
        ], ['pto', 'irs']),
        ('07', 'Satarken: FIRPTA kesintisi', [
            'Yabancı bir satıcı ABD\'deki gayrimenkulünü sattığında alıcı, satış bedelinin %15\'ini keserek IRS\'e yatırmakla yükümlüdür. Alıcı mülkü kendi konutu olarak kullanacaksa ve bedel $1.000.000\'ı aşmıyorsa oran %10\'dur; bedel $300.000 veya altındaysa kesinti gerekmez (alıcı veya ailesi, devirden sonraki ilk iki 12 aylık dönemde mülkün kullanıldığı günlerin en az yarısında orada oturmayı planlamalıdır).',
            'Kesinti verginin kendisi değil, bir ön ödemedir: gerçek vergi borcu kesintiden azsa fark, ABD vergi beyannamesiyle geri istenir. Satıştan önce IRS\'ten daha düşük kesinti için belge (withholding certificate) istenebilir. Bu yüzden çıkış planını alım sırasında yapın.',
        ], ['cfr1445', 'firpta_ex']),
        ('08', 'Satın almadan önce kontrol listesi', [
            '1. Pasaport ve adres belgesi; nakit alımda paranın kaynağını gösteren banka belgeleri; krediyle alımda bankanın ön onayı.',
            '2. Mülkiyet yapısı (şahıs, LLC, trust) için avukat ve vergi danışmanı görüşü, sözleşme imzalanmadan önce.',
            '3. Dairelerde kondominyum belgeleri: bütçe, aidat, özel aidatlar, kiralama kuralları, bina denetimleri.',
            '4. Sigorta teklifi ve sel bölgesi; emlak vergisinin yeni vergi değerine göre tahmini.',
            '5. Kira geliri planlanıyorsa net getirinin <a href="/yatirim/">yatırım hesaplayıcısıyla</a> hesaplanması; FIRPTA dahil çıkış senaryosu.',
            '6. Havale talimatlarının tapu şirketiyle telefonda teyidi.',
        ], []),
        ('09', 'Bir sonraki adım', [
            'Bütçenize ve amacınıza göre bölgeleri mahalle raporlarında karşılaştırabilirsiniz; örneğin ' + hood('brickell', 'Brickell') + ', ' + hood('edgewater', 'Edgewater') + ', ' + hood('coral-gables', 'Coral Gables') + ', ' + hood('coconut-grove', 'Coconut Grove') + ', ' + hood('sunny-isles', 'Sunny Isles Beach') + ', ' + hood('aventura', 'Aventura') + ', ' + hood('key-biscayne', 'Key Biscayne') + ' ve ' + hood('fort-lauderdale', 'Fort Lauderdale') + '. Yeni bir binadan almayı düşünüyorsanız <a href="/rehberler/proje-asamasindan-daire-almak/">proje aşamasından daire alma rehberine</a> ve <a href="/yeni-projeler/">yeni projeler sayfasına</a> bakın.',
        ], []),
    ]
    faq = [
        ('Türk vatandaşı olarak Miami\'de ev alabilir miyim?', 'Evet. ABD\'de mülk satın almak için vatandaşlık veya oturma izni gerekmez. Florida\'nın 2023 tarihli SB 264 yasası yalnızca Çin, Rusya, İran, Kuzey Kore, Küba, Venezuela ve Suriye ile bağlantılı alıcılara kısıtlama getirir; Türkiye bu listede yoktur (Florida Senate).'),
        ('Miami\'de ev almak oturma izni veya vize sağlar mı?', 'Hayır. ABD\'de mülk sahibi olmak tek başına vize, oturma izni veya yeşil kart hakkı vermez. Vize seçeneklerini bir göçmenlik avukatıyla ayrıca değerlendirmeniz gerekir.'),
        ('Miami\'de ev alırken tapu masrafı ne kadar?', 'Florida\'da tapu devrinde her $100 için $0,70 belge damga vergisi ödenir; Miami-Dade\'de oran $0,60\'tır ve müstakil ev dışındaki mülklerde her $100 için $0,45 ek vergi eklenir. Krediyle alımda ipotek üzerinden her $100 için $0,35 damga vergisi vardır (Florida Department of Revenue, GT-800014). Tapu sigortası ve kayıt ücretleri bunlardan ayrıdır; kimin ödeyeceği sözleşmede yazar.'),
        ('Yabancılar Florida\'da homestead muafiyetinden yararlanabilir mi?', 'Homestead muafiyeti, mülkü Florida\'daki daimi ikametgâhı yapan kişiler içindir; yurt dışında yaşayan bir alıcı yararlanamaz. Homestead olmayan mülklerde vergi değerinin yıllık artış sınırı Amendment 3 ile 2027 vergi listesinden itibaren %10\'dan %5\'e iniyor (Florida DOR, 5 Kasım 2026). Bu bilgi vergi tavsiyesi değildir.'),
        ('Yabancı satıcı evini satarken ne kadar vergi kesilir?', 'FIRPTA kuralına göre alıcı, yabancı satıcının satış bedelinin genellikle %15\'ini keserek IRS\'e yatırır. Alıcının oturacağı konutlarda bedel $1.000.000\'a kadarsa oran %10, $300.000 veya altındaysa kesinti yoktur (26 CFR 1.1445-1; IRS, Temmuz 2026). Fazla kesilen tutar beyannameyle geri istenebilir. Bu bilgi vergi tavsiyesi değildir.'),
    ]
    return dict(
        slug='yabanci-olarak-ev-almak', url=url, cs=CS1,
        title='Yabancı Olarak Miami\'de Ev Almak: Adım Adım Süreç (2026) | Aleyna Bozoklar',
        desc='Türk vatandaşı olarak Miami\'de ev almak: Florida SB 264 kısıtlamaları, teklif ve emanet süreci, tapu damga vergisi, mülkiyet yapısı, emlak ve kira vergileri, satışta FIRPTA; resmi kaynaklı.',
        og='Yabancı olarak Miami\'de ev almak: adım adım süreç', headline='Yabancı olarak Miami\'de ev almak: kısıtlamalar, adım adım süreç, kapanış masrafları ve vergiler (2026)',
        crumb='Yabancı olarak ev almak', tab='Yabancı olarak ev almak',
        h1='Yabancı olarak Miami\'de ev almak: <em>adım adım süreç</em>',
        lead='Vatandaşlık şartı var mı, Türk vatandaşları kısıtlamaya tabi mi, süreç nasıl ilerler, kapanışta ne ödenir ve sahip olduktan sonra hangi vergiler çıkar? Her kural resmi kaynağıyla.',
        date_iso='2026-11-30', date='30 Kasım 2026', stats=stats, sections=sections, faq=faq,
        sources=list(CS1.values()), cta=('/mahalle-raporlari/', 'Mahalle raporlarını inceleyin'), css=[], note=NOTE_BUY)


# ---------------------------------------------------------------- Rehber 2: proje aşamasından daire almak
CS2 = pick('cervera', 'fs202', 'fs503', 'fdor_ds', 'cfr1445')


def build_precon():
    url = BASE + '/rehberler/proje-asamasindan-daire-almak/'
    stats = [
        ('15 gün', 'Yasal cayma hakkı', 'Geliştiriciden daire alan alıcı, sözleşmeyi imzalayıp yasanın istediği tüm belgeleri aldıktan sonraki 15 gün içinde yazılı bildirimle sözleşmeyi feshedebilir. Kaynak: ' + link(CS2['fs503'][1], 'Fla. Stat. 718.503') + ' (2026).'),
        ('%10', 'Emanette kalması zorunlu kısım', 'Geliştirici, inşaat büyük ölçüde tamamlanana kadar satış bedelinin %10\'una kadar olan ödemeleri emanet hesabında tutmak zorundadır; fazlası sözleşme izin veriyorsa inşaatta kullanılabilir. Kaynak: ' + link(CS2['fs202'][1], 'Fla. Stat. 718.202') + ' (2026).'),
        ('58 / 71', 'Teslim öncesi %40 veya %50', 'Ödeme planı bilinen 71 projenin 58\'inde teslimden önce ödenen toplam depozito satış bedelinin %40\'ı (34 proje) veya %50\'si (24 proje). Kaynak: ' + link(CS2['cervera'][1], 'Cervera Development Market Study') + ', Q3 2026.'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            'Proje aşamasından (pre-construction) daire alırken satış bedelinin bir bölümünü inşaat sürerken taksitlerle depozito olarak ödersiniz, kalanını teslimde kapanışta ödersiniz. Miami\'deki projelerde teslim öncesi toplam depozito çoğunlukla bedelin %40\'ı veya %50\'sidir.',
            'Florida kondominyum kanunu bu alımda alıcıya iki önemli güvence verir: sözleşmeyi imzalayıp tüm belgeleri aldıktan sonra <strong>15 günlük cayma hakkı</strong> ve depozitoların <strong>emanet hesabında</strong> tutulması. Ancak bu güvencelerin sınırları vardır: bedelin %10\'unu aşan depozitolar, sözleşme izin veriyorsa inşaatta kullanılabilir. Riskleri anlamak için ödeme takvimini, emanet maddesini ve geliştiricinin belgelerini imzadan önce okuyun.',
        ], []),
        ('02', 'Ödeme takvimi nasıl işler?', [
            'Depozito genellikle sözleşmede bir ilk ödeme ve ardından belirli tarihlerde veya inşaat aşamalarında (temel atma, kaba inşaatın tamamlanması / top off) yapılan ödemelerle tamamlanır. Kalan tutar teslimde, kapanışta ödenir.',
            'Cervera\'nın Q3 2026 piyasa çalışmasındaki 83 projeden ödeme planı bilinen 71\'inde teslim öncesi toplam depozito 34 projede %40, 24 projede %50, 7 projede %30; kalan 6 projede farklı oranlardadır. Sözleşmedeki ilk ödeme en sık %20 (36 proje) veya %10\'dur (18 proje).',
            'Örnek: Six Fisher Island\'da plan, sözleşmede %20, 90 gün sonra %10, 180 gün sonra %10 ve teslimde %60 şeklindedir. Her projenin güncel planı <a href="/yeni-projeler/">yeni projeler sayfasında</a> yer alır; planlar geliştiricinin beyanıdır ve değişebilir.',
        ], ['cervera']),
        ('03', 'Depozitonuz nerede durur?', [
            '<strong>İlk %10:</strong> Fla. Stat. 718.202\'ye göre geliştirici, inşaat büyük ölçüde tamamlanmadan önce alınan ve satış bedelinin %10\'una kadar olan tüm ödemeleri bir emanet hesabına yatırmak zorundadır. Emanet acentesi geliştiriciden bağımsız olmalıdır; banka, Florida Barosu\'na kayıtlı avukat, lisanslı emlak brokeri veya tapu sigorta şirketi gibi yasanın saydığı kurumlardan biri olabilir. İsterseniz emanet acentesinden depozito makbuzu alabilirsiniz.',
            '<strong>%10\'u aşan kısım:</strong> Ayrı bir özel emanet hesabına yatırılır. Sözleşme izin veriyorsa geliştirici, inşaat başladıktan sonra bu kısmı inşaat ve geliştirmenin fiili maliyetleri için kullanabilir; maaşlar, pazarlama, kredi masrafları ve avukat ücretleri bu kullanıma dahil değildir. Bu izin, sözleşmenin ilk sayfasında ve alıcının imzasının hemen üstünde kalın harflerle yazılmak zorundadır ("MAY BE USED FOR CONSTRUCTION PURPOSES BY THE DEVELOPER").',
            '<strong>Ne anlama gelir:</strong> Teslim öncesi %40–50 ödediğiniz bir projede depozitonuzun ilk %10\'u emanette kalırken geri kalanı inşaata harcanmış olabilir. Proje durursa bu kısmın geri alınması geliştiricinin mali durumuna ve hukuki sürece bağlı kalır. Geliştiricinin geçmiş projelerini, finansmanını ve satış oranını bu yüzden önemseyin.',
            '<strong>Faiz:</strong> Sözleşmeyi usulüne uygun feshederseniz depozito, varsa işleyen faiziyle size iade edilir. Sözleşmede faiz konusunda hüküm yoksa faiz kapanışta geliştiriciye kalır.',
        ], ['fs202']),
        ('04', '15 günlük cayma hakkı', [
            'Fla. Stat. 718.503\'e göre geliştiriciyle yapılan satış sözleşmesi, alıcı tarafından 15 gün içinde feshedilebilir. Süre, sözleşmeyi imzaladığınız ve yasanın istediği tüm belgeleri aldığınız tarihten itibaren işler. Fesih, geliştiriciye yazılı bildirimle yapılır. Bu hakkın ortadan kaldırıldığı her türlü feragat maddesi geçersizdir; hak kapanışta sona erer.',
            'Belgelerde alıcının aleyhine olacak şekilde teklifi esaslı biçimde değiştiren bir değişiklik yapılırsa, değişikliğin size teslim edildiği tarihten itibaren yeniden 15 günlük fesih hakkınız olur. Bütçedeki maliyet farkları bu kapsamda esaslı değişiklik sayılmaz.',
            '31 Aralık 2024\'ten sonra yapılan sözleşmelerde, derneğin milestone denetimi, devir denetimi raporu (turnover inspection) veya yapısal bütünlük rezerv çalışması (SIRS) yaptırmak zorunda olup olmadığı ve bunları tamamlayıp tamamlamadığı sözleşmede belirgin biçimde yazılmalıdır.',
        ], ['fs503']),
        ('05', 'Hangi belgeleri almalısınız?', [
            'Geliştirici, satıştan önce alıcıya tanıtım belgesini (prospectus veya offering circular) ve ekleri vermek zorundadır. Bunların arasında kondominyum beyannamesi (declaration), dernek kuruluş belgeleri ve iç yönetmelik (bylaws), tahmini işletme bütçesi ve gider tablosu, bir yıldan uzun yönetim ve bakım sözleşmeleri, satış sözleşmesi örneği, kat ve vaziyet planı ile milestone denetimi, SIRS ve devir denetimi hakkında bilgi veya beyan bulunur.',
            'Özellikle şunlara bakın: tahmini aidat ve bütçe; kiralama kuralları (en kısa kira süresi, yılda kaç kez kiralanabileceği, kısa dönem kiralama izni); sözleşmenin devri (assignment) mümkün mü ve ücreti ne; tahmini teslim tarihi ve gecikmede haklarınız; teslim edilecek dairenin standartları ve geliştiricinin değişiklik yapma hakkı.',
        ], ['fs503']),
        ('06', 'Riskler ve dikkat edilecekler', [
            '<strong>Gecikme:</strong> Teslim tarihleri tahminidir. Sözleşmede geliştiricinin daireyi en geç ne zaman teslim etmesi gerektiğini ve bu tarih aşılırsa haklarınızı kontrol edin.',
            '<strong>Teslimde finansman:</strong> Kalan tutarı krediyle ödeyecekseniz kredi, teslim tarihindeki faiz oranlarına, banka şartlarına ve ekspertiz değerine göre verilir. Ekspertiz değeri sözleşme bedelinin altında kalırsa farkı nakit kapatmanız gerekebilir. Kredi alamamak birçok geliştirici sözleşmesinde sözleşmeden çekilme sebebi değildir; bu durumda depozito kaybı riski doğar.',
            '<strong>Aidat ve bütçe:</strong> Tanıtım belgesindeki bütçe bir tahmindir; ilk yıllarda aidat değişebilir.',
            '<strong>Kiralama kuralları:</strong> Bazı binalar en kısa kira süresini ve yıllık kiralama sayısını sınırlar (örneğin The Residences at 1428 Brickell için çalışmada "en az 6 ay, yılda 2 kez" kuralı yer alıyor). Yatırım amacıyla alıyorsanız bunu imzadan önce beyannameden teyit edin ve net getiriyi <a href="/yatirim/">yatırım hesaplayıcısıyla</a> hesaplayın.',
            '<strong>Geliştirici ve satış oranı:</strong> Geliştiricinin tamamladığı projeler, inşaat finansmanı ve satılan daire oranı riskin önemli göstergeleridir. <a href="/yeni-projeler/">Yeni projeler sayfasında</a> her proje için geliştirici, mimar ve satılan daire oranı (Q3 2026) yer alır.',
        ], ['cervera']),
        ('07', 'Teslim ve kapanış', [
            'İnşaat bittiğinde ve iskân belgesi alındığında geliştirici kapanış tarihini bildirir. Kapanıştan önce daireyi gezerek eksiklik listesi (punch list) çıkarın. Kalan bedel ve kapanış masrafları kapanışta ödenir.',
            'Florida\'da tapu devrinde her $100 için $0,70, Miami-Dade\'de $0,60 artı müstakil ev dışındaki mülklerde $0,45 ek belge damga vergisi uygulanır. Geliştirici sözleşmelerinde damga vergisi, tapu sigortası ve dernek başlangıç katkı payı gibi kalemlerin kimin tarafından ödeneceği sözleşmede yazar; teklif aşamasında bu kalemleri sorun.',
            'Daireyi ileride yabancı bir satıcı olarak satarsanız alıcı, satış bedelinin genellikle %15\'ini FIRPTA kapsamında keserek IRS\'e yatırır. Ayrıntılar <a href="/rehberler/yabanci-olarak-ev-almak/">yabancı olarak ev alma rehberinde</a>.',
        ], ['fdor_ds', 'cfr1445']),
        ('08', 'İmzadan önce kontrol listesi', [
            '1. Ödeme takvimi: her taksitin tarihi veya inşaat aşaması ve toplam teslim öncesi depozito.',
            '2. Emanet maddesi: emanet acentesinin adı; %10\'u aşan depozitonun inşaatta kullanılıp kullanılmayacağı.',
            '3. Tanıtım belgesi ve ekleri eksiksiz teslim edildi mi? 15 günlük sürenin başladığı tarih.',
            '4. Kiralama kuralları, devir (assignment) hakkı, tahmini aidat.',
            '5. En geç teslim tarihi ve gecikmede haklar; teslimde finansman planı.',
            '6. Sözleşmenin bir Florida avukatına incelettirilmesi.',
        ], []),
        ('09', 'Bir sonraki adım', [
            'Yeni projelerin yoğunlaştığı bölgelerin fiyat, aidat ve kira bilgileri mahalle raporlarında: ' + hood('brickell', 'Brickell') + ', ' + hood('downtown-miami', 'Downtown Miami') + ', ' + hood('edgewater', 'Edgewater') + ', ' + hood('south-beach', 'South Beach') + ', ' + hood('surfside', 'Surfside') + ', ' + hood('bal-harbour', 'Bal Harbour') + ', ' + hood('sunny-isles', 'Sunny Isles Beach') + ', ' + hood('coconut-grove', 'Coconut Grove') + ' ve ' + hood('coral-gables', 'Coral Gables') + '. Belirli bir projenin fiyat listesi ve kat planları için <a href="/yeni-projeler/">yeni projeler sayfasından</a> talepte bulunabilirsiniz.',
        ], []),
    ]
    faq = [
        ('Miami\'de proje aşamasından daire alırken ne kadar depozito ödenir?', 'Cervera\'nın Q3 2026 piyasa çalışmasında ödeme planı bilinen 71 projenin 34\'ünde teslim öncesi toplam depozito %40, 24\'ünde %50, 7\'sinde %30\'dur. İlk ödeme genellikle sözleşmede %20 veya %10\'dur; kalan tutar teslimde ödenir.'),
        ('Geliştirici sözleşmesinden cayabilir miyim?', 'Evet. Fla. Stat. 718.503\'e göre sözleşmeyi imzalayıp yasanın istediği tüm belgeleri aldıktan sonraki 15 gün içinde geliştiriciye yazılı bildirimle sözleşmeyi feshedebilirsiniz. Bu hakkın kaldırıldığı feragat maddeleri geçersizdir; belgelerde aleyhinize esaslı bir değişiklik yapılırsa yeniden 15 gün hakkınız olur. Bu bilgi hukuk tavsiyesi değildir.'),
        ('Depozitom güvende mi?', 'Fla. Stat. 718.202\'ye göre satış bedelinin %10\'una kadar olan depozito, geliştiriciden bağımsız bir emanet hesabında tutulmak zorundadır. %10\'u aşan kısım, sözleşme izin veriyorsa ve bu ilk sayfada kalın harflerle yazılıysa inşaat başladıktan sonra inşaat maliyetleri için kullanılabilir. Bu kısım proje durursa emanet güvencesinde değildir.'),
        ('Teslimde kredi bulamazsam ne olur?', 'Birçok geliştirici sözleşmesinde kredi alamamak sözleşmeden çekilme sebebi değildir; kalan tutar ödenmezse depozito kaybı riski doğar. Kredi, teslim tarihindeki faiz oranlarına, banka şartlarına ve ekspertiz değerine göre verilir. Sözleşmenin finansman maddesini imzadan önce bir avukata inceletin. Bu bilgi finansman tavsiyesi değildir.'),
        ('Proje aşamasındaki daireyi teslimden önce satabilir miyim?', 'Bu, sözleşmenin devir (assignment) maddesine bağlıdır. Bazı geliştiriciler devri yasaklar, bazıları belirli bir ödeme yüzdesinden sonra ve ücret karşılığında izin verir. Devir hakkını ve ücretini imzadan önce sözleşmede kontrol edin.'),
    ]
    return dict(
        slug='proje-asamasindan-daire-almak', url=url, cs=CS2,
        title='Proje Aşamasından Daire Almak: Depozito Takvimi ve Riskler (2026) | Aleyna Bozoklar',
        desc='Miami\'de proje aşamasından (pre-construction) daire almak: depozito takvimleri, emanet hesabı ve %10 kuralı, 15 günlük cayma hakkı, alınması gereken belgeler, riskler ve teslim; Florida yasalarıyla.',
        og='Proje aşamasından daire almak: depozito takvimi ve riskler', headline='Proje aşamasından daire almak: Miami\'de depozito takvimi, emanet hesabı, 15 günlük cayma hakkı ve riskler (2026)',
        crumb='Proje aşamasından daire', tab='Proje aşamasından daire',
        h1='Proje aşamasından daire almak: <em>depozito takvimi ve riskler</em>',
        lead='Depozito ne zaman ve ne kadar ödenir, para nerede durur, hangi durumda geri alınır, imzadan sonra cayma hakkınız var mı? Florida kondominyum kanunu ve 83 projenin ödeme planlarıyla.',
        date_iso='2026-11-30', date='30 Kasım 2026', stats=stats, sections=sections, faq=faq,
        sources=list(CS2.values()), cta=('/yeni-projeler/', 'Yeni projeleri inceleyin'), css=[], note=NOTE_PRE)


GUIDES = [build_foreign, build_precon]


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
