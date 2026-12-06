# -*- coding: utf-8 -*-
"""Haftalık rehber sayfaları (7 Aralık 2026 haftası): yabancı alıcı için konut kredisi; LLC ile mülk almak ve ABD veraset vergisi.

Şablon: rehberler/index.html, düzen: neden-miami. Her rakam kaynağı ve tarihiyle burada tutulur.
Kullanım: python3 tools/build_guides_2026_12_07.py
"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
BASE = 'https://miamievim.com'
NOTE_LOAN = 'Bu sayfa genel bilgilendirme amaçlıdır; finansman, hukuk veya vergi tavsiyesi değildir. Faiz oranları, kredi şartları ve banka programları sık değişir ve kişiye göre farklılık gösterir; karar vermeden önce birden fazla bankadan yazılı teklif alın ve sözleşmeyi bir Florida avukatına inceletin.'
NOTE_LLC = 'Bu sayfa genel bilgilendirme amaçlıdır; hukuk, vergi veya finansman tavsiyesi değildir. Mülkiyet yapısının vergi sonuçları kişinin vatandaşlığına, ikametine, Türkiye\'deki vergi durumuna ve yapının ayrıntılarına göre değişir; satın almadan önce uluslararası vergi konusunda deneyimli bir vergi danışmanına ve bir Florida avukatına başvurun.'


def link(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{E(t)}</a>'


def hood(i, name):
    return f'<a href="/mahalle-raporlari/{i}/">{E(name)}</a>'


# Ortak kaynaklar (Aralık 2026 erişimi)
S = {
    'fnma_b2': ('Fannie Mae Selling Guide B2-2-02: Non–U.S. Citizen Borrower Eligibility Requirements (Selling Guide, 4 Kasım 2026)', 'https://selling-guide.fanniemae.com/sel/b2-2-02/non-us-citizen-borrower-eligibility-requirements'),
    'fnma_b4': ('Fannie Mae Selling Guide B4-2.1-03: Ineligible Projects (Selling Guide, 4 Kasım 2026)', 'https://selling-guide.fanniemae.com/sel/b4-2.1-03/ineligible-projects'),
    'pmms': ('Freddie Mac: Primary Mortgage Market Survey (3 Aralık 2026)', 'https://www.freddiemac.com/pmms'),
    'cfpb': ('CFPB: Loan Estimate ve Closing Disclosure (son güncelleme 25 Haziran 2026)', 'https://www.consumerfinance.gov/about-us/blog/loan-estimate-and-closing-disclosure-choose-right-home-loans'),
    'fdor_ds': ('Florida Department of Revenue: GT-800014, Documentary Stamp Tax', 'https://floridarevenue.com/forms_library/current/gt800014.pdf'),
    'fs199': ('Florida Statutes 199.133: Nonrecurring tax on mortgages (2 mills)', 'https://m.flsenate.gov/Statutes/199.133'),
    'fdor_int': ('Florida Department of Revenue: Nonrecurring Intangible Tax', 'https://floridarevenue.com/taxes/taxesfees/Pages/nonrecurring_intangible_tax.aspx'),
    'irs_est': ('IRS: Estate tax for nonresidents not citizens of the United States (28 Haziran 2026 güncellemesi)', 'https://www.irs.gov/businesses/small-businesses-self-employed/estate-tax-for-nonresidents-not-citizens-of-the-united-states'),
    'irs_706na': ('IRS: Instructions for Form 706-NA (Rev. 09/2025; sayfa 30 Nisan 2026 güncellemesi)', 'https://www.irs.gov/instructions/i706na'),
    'irs_treaty': ('IRS: Estate & gift tax treaties (international) (8 Eylül 2026 güncellemesi)', 'https://www.irs.gov/businesses/small-businesses-self-employed/estate-gift-tax-treaties-international'),
    'usc2001': ('26 U.S. Code § 2001(c): Rate schedule (Cornell LII)', 'https://www.law.cornell.edu/uscode/text/26/2001'),
    'sunbiz': ('Florida Department of State, Division of Corporations (Sunbiz): LLC Fees', 'https://dos.fl.gov/sunbiz/forms/fees/llc-fees/'),
    'f5472': ('CPA Practice Advisor: Protecting Non-Resident Clients From the $25,000 IRS Form 5472 Trap (5 Ağustos 2026)', 'https://www.cpapracticeadvisor.com/2026/08/05/protecting-non-resident-clients-from-the-25000-irs-form-5472-trap/188016/'),
    'boi': ('Harvard Law School Forum on Corporate Governance: FinCEN Permanently Eliminates BOI Reporting Requirements for US Companies and US Persons (27 Ağustos 2026)', 'https://corpgov.law.harvard.edu/2026/08/27/fincen-permanently-eliminates-boi-reporting-requirements-for-us-companies-and-us-persons/'),
    'fs201': ('Florida Statutes 201.02: Tax on deeds and other instruments relating to real property (2026 sürümü)', 'https://flsenate.gov/Laws/Statutes/2026/0201.02'),
}


def pick(*keys):
    return {k: S[k] for k in keys}


# ---------------------------------------------------------------- Rehber 1: yabancı alıcı için konut kredisi
CS1 = pick('fnma_b2', 'fnma_b4', 'pmms', 'cfpb', 'fdor_ds', 'fs199', 'fdor_int')


def build_loan():
    url = BASE + '/rehberler/yabanci-alici-konut-kredisi/'
    stats = [
        ('%7,21', '30 yıllık sabit faiz, ABD ortalaması', 'Freddie Mac\'in haftalık anketinde 3 Aralık 2026 itibarıyla 30 yıllık sabit faizli konut kredisinin ortalaması %7,21, 15 yıllığın %6,50\'dir. Bu, ABD\'de yaşayan alıcılara verilen kredilerin ortalamasıdır; yabancı uyruklulara yapılan teklifler bankaya göre farklı olur. Kaynak: ' + link(CS1['pmms'][1], 'Freddie Mac PMMS') + '.'),
        ('%0,2', 'Florida\'da tek seferlik ipotek vergisi', 'Florida\'daki bir mülkle teminat altına alınan kredi için borç tutarının binde 2\'si (2 mills) oranında tek seferlik vergi ödenir; buna borç senedi üzerinden her $100 için $0,35 damga vergisi eklenir. Kaynak: ' + link(CS1['fs199'][1], 'Fla. Stat. 199.133') + ', ' + link(CS1['fdor_ds'][1], 'Florida DOR') + '.'),
        ('3 iş günü', 'Kapanıştan önce son maliyet dökümü', 'Tüketici konut kredilerinde banka, başvurudan sonraki 3 iş günü içinde kredi tahmini (Loan Estimate), kapanıştan en az 3 iş günü önce kapanış açıklamasını (Closing Disclosure) vermek zorundadır. Kaynak: ' + link(CS1['cfpb'][1], 'CFPB') + '.'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            'Evet: ABD vatandaşı veya ABD\'de oturum sahibi olmadan da Miami\'de krediyle ev veya daire alabilirsiniz. ABD\'de yaşamayan alıcılar için bazı bankaların "foreign national" adı verilen özel konut kredisi programları vardır.',
            'Bu krediler, ABD\'de yaşayan bir alıcının kullandığı standart kredilerden farklı kurallarla verilir: peşinat, faiz, istenen belgeler ve kabul edilen mülk türleri bankadan bankaya değişir. Bu yüzden ev aramaya başlamadan önce en az iki üç bankadan ön onay (pre-approval) almanız, hem bütçenizi netleştirir hem de teklifinizi satıcının gözünde güçlendirir.',
        ], []),
        ('02', 'Neden ayrı bir kredi türü?', [
            'ABD\'de konut kredilerinin büyük bölümü, bankalardan bu kredileri satın alan Fannie Mae ve Freddie Mac\'in kurallarına göre verilir. Fannie Mae\'nin kuralları (Selling Guide B2-2-02), ABD vatandaşı olmayanlara verilen kredileri ABD\'de yasal olarak bulunan daimi veya geçici oturum sahipleri için ABD vatandaşlarıyla aynı şartlarla kabul eder; ABD\'de yasal ikameti olmayan yurt dışında yaşayan alıcılar bu kapsamın dışındadır.',
            'Bu nedenle Türkiye\'de yaşayan bir alıcıya verilen kredi, genellikle bankanın kendi bilançosunda tuttuğu (portföy) bir krediyle veya özel bir programla sağlanır. Sonuç olarak şartlar standart değildir: aynı alıcıya iki banka çok farklı peşinat ve faiz teklif edebilir. Teklifleri yazılı alıp yan yana karşılaştırın.',
        ], ['fnma_b2']),
        ('03', 'Bankalar neye bakar?', [
            '<strong>Kimlik ve ikamet:</strong> Pasaport, gerekiyorsa vize bilgisi ve Türkiye\'deki adres belgesi.',
            '<strong>Gelir ve varlıklar:</strong> ABD\'de kredi geçmişiniz yoksa banka; yurt dışındaki gelirinizi, banka hesap dökümlerinizi ve bazen bankanızdan alınan referans mektubunu ister. Belgelerin İngilizce tercümesi gerekebilir. Peşinatın ve kapanış masraflarının hangi hesaptan geleceğini gösteren dökümler de istenir.',
            '<strong>Rezerv:</strong> Birçok banka, kapanıştan sonra hesabınızda belirli sayıda aylık taksiti karşılayacak tutarın kalmasını şart koşar. Bu tutar bankaya ve kredi büyüklüğüne göre değişir.',
            '<strong>Mülk türü ve kullanım:</strong> Kendi kullanımınız için mi, kiraya vermek için mi aldığınız; müstakil ev mi, kondominyum dairesi mi olduğu; dairelerde binanın durumu ve kiralama kuralları kredinin onayını ve şartlarını etkiler.',
            '<strong>Ekspertiz:</strong> Banka mülkü kendi seçtiği bir eksperle değerlendirir. Ekspertiz değeri satış bedelinin altında kalırsa kredi tutarı düşer ve farkı nakit kapatmanız gerekebilir.',
        ], []),
        ('04', 'Daire alıyorsanız: bina krediye uygun mu?', [
            'Kondominyumlarda banka yalnızca sizi değil binayı da inceler. Dernek bir anket formu (condo questionnaire) doldurur; bütçe, rezervler, özel aidatlar (special assessment), dava durumu ve bina denetimleri sorulur.',
            'Örneğin Fannie Mae\'nin 4 Kasım 2026 tarihli kurallarına (B4-2.1-03) göre güvenliği, yapısal bütünlüğü veya oturulabilirliği ciddi biçimde etkileyen onarım ihtiyacı olan binalar krediye uygun değildir; önümüzdeki 12 ay içinde ödenmesi gereken ve daire başına $10.000\'ı aşan finanse edilmemiş onarımlar da bu kapsamdadır. Son 3 yıl içinde yapılmış bir yapısal veya mekanik denetim varsa banka raporu incelemek zorundadır. Yabancı uyruklulara kredi veren bankaların kendi programları olsa da benzer soruları sorarlar.',
            'Pratikte bu, Florida\'nın bina denetimi ve rezerv kuralları (milestone denetimi ve SIRS) sonrasında özel aidat kararı alan bazı binalarda kredi bulmanın zorlaşabileceği anlamına gelir. Teklif vermeden önce bankanıza binanın adını verip krediye uygun olup olmadığını sorun.',
        ], ['fnma_b4']),
        ('05', 'Adım adım süreç ve takvim', [
            '<strong>1. Ön onay.</strong> Bankaya gelir ve varlık belgelerinizi verip ön onay mektubu alın. Mektup, teklifinize eklenir.',
            '<strong>2. Teklif ve sözleşme.</strong> Satış sözleşmesine bir finansman şartı (financing contingency) koyabilirsiniz: belirli bir süre içinde kredi onayı alamazsanız depozitonuzu kaybetmeden sözleşmeden çekilme hakkı. Bu şartın süresi ve koşulları sözleşmede yazar; nakit alıcılarla rekabet edilen durumlarda satıcılar bu şartı istemeyebilir.',
            '<strong>3. Başvuru ve kredi tahmini.</strong> Tüketici konut kredilerinde banka, başvurudan sonraki 3 iş günü içinde faiz, aylık taksit ve tahmini kapanış masraflarını gösteren kredi tahmini (Loan Estimate) vermek zorundadır. Farklı bankaların tahminlerini aynı formatta karşılaştırabilirsiniz.',
            '<strong>4. Ekspertiz, sigorta ve bina incelemesi.</strong> Banka ekspertiz yaptırır, konut sigortası (ve sel bölgesindeyse sel sigortası) poliçesini ister, dairelerde bina belgelerini inceler.',
            '<strong>5. Onay ve kapanış açıklaması.</strong> Kredi onaylandıktan sonra kapanıştan en az 3 iş günü önce kesin rakamları gösteren kapanış açıklaması (Closing Disclosure) gelir. Kredi tahminiyle karşılaştırın; açıklanamayan farkları kapanıştan önce sorun.',
            '<strong>6. Kapanış.</strong> Kredi belgeleri imzalanır, banka parayı tapu şirketine gönderir ve tapu ile ipotek ilçe kayıtlarına tescil edilir. Belgelerin bir kısmı yurt dışında noter ve apostil ile imzalanabilir; bankanın uzaktan imzayı kabul edip etmediğini başta sorun.',
            'Not: Kredi tahmini ve kapanış açıklaması kuralları tüketici konut kredileri içindir. Bir şirket (LLC) adına veya ticari amaçlı verilen kredilerde farklı belgeler kullanılabilir.',
        ], ['cfpb']),
        ('06', 'Krediye bağlı kapanış masrafları', [
            '<strong>Damga vergisi (borç senedi):</strong> Florida\'da kredi senedi üzerinden her $100 borç için $0,35 belge damga vergisi ödenir.',
            '<strong>İpotek vergisi (intangible tax):</strong> Florida\'daki gayrimenkulle teminat altına alınan borçlarda tek seferlik, binde 2 (2 mills) oranında vergi vardır. Yasal yükümlü banka olsa da bu tutar genellikle alıcıya yansıtılabilir; kapanış açıklamasında görürsünüz.',
            '<strong>Örnek hesap:</strong> $500.000\'lık bir kredide damga vergisi $1.750 (500.000 / 100 × 0,35), ipotek vergisi $1.000 (500.000 × 0,002) olur. Bunlara bankanın dosya ve ekspertiz ücretleri, bankanın tapu sigortası poliçesi (lender\'s title policy) ve kayıt ücretleri eklenir.',
            'Tapu devrine ait damga vergisi ve diğer alım masrafları krediden bağımsızdır; bunlar için <a href="/yatirim/">yatırım sayfasındaki</a> maliyet kalemlerine bakabilirsiniz.',
        ], ['fdor_ds', 'fs199', 'fdor_int']),
        ('07', 'Faiz, kur ve geri ödeme', [
            'Freddie Mac\'in 3 Aralık 2026 anketinde 30 yıllık sabit faizli kredilerin ABD ortalaması %7,21, 15 yıllıkların %6,50\'dir. Bu rakamlar ABD\'de yaşayan alıcılara verilen kredilerin ortalamasıdır; yabancı uyruklulara yapılan tekliflerin bu ortalamayla karşılaştırılması, teklifin piyasaya göre nerede durduğunu anlamanıza yardımcı olur.',
            '<strong>Sabit mi, değişken mi?</strong> Bazı bankalar yabancı alıcılara yalnızca belirli bir süre sabit kalan, sonra değişen faizli (ARM) kredi sunar. Faizin ne zaman ve hangi endekse göre değişeceğini, üst sınırını ve erken ödeme cezası olup olmadığını sorun.',
            '<strong>Kur riski:</strong> Kredi dolar cinsindendir. Geliriniz Türk lirası veya euro ise taksitlerin sizin para biriminizdeki karşılığı kurla birlikte değişir. Kira geliriyle ödemeyi planlıyorsanız kira, aidat, vergi ve sigortayı düştükten sonra kalan tutarı <a href="/yatirim/">yatırım hesaplayıcısıyla</a> hesaplayın.',
            '<strong>Ödeme:</strong> Taksitler genellikle ABD\'deki bir banka hesabından otomatik ödemeyle tahsil edilir; bazı bankalar kredi için kendi bünyelerinde hesap açılmasını şart koşar.',
        ], ['pmms']),
        ('08', 'Başvurmadan önce kontrol listesi', [
            '1. En az iki üç bankadan yazılı ön onay ve kredi tahmini; peşinat oranı, faiz türü, vade, erken ödeme cezası ve rezerv şartı.',
            '2. Gelir ve varlık belgeleri, son aylara ait banka dökümleri, gerekirse İngilizce tercümeleri; peşinatın geleceği hesabın belgeleri.',
            '3. Daire alıyorsanız binanın krediye uygunluğu (özel aidatlar, denetimler, kiralama kuralları) teklif vermeden önce.',
            '4. Satış sözleşmesindeki finansman şartının süresi ve koşulları.',
            '5. Mülkün kimin adına alınacağı (şahıs veya şirket): şirket adına alımda kredi seçenekleri ve şartları değişir. Ayrıntılar <a href="/rehberler/llc-ile-mulk-almak/">LLC ile mülk alma rehberinde</a>.',
            '6. Havale talimatlarının tapu şirketi ve bankayla bildiğiniz bir numaradan telefonda teyidi: e-postayla gelen "hesap değişti" mesajları yaygın bir dolandırıcılık yöntemidir.',
        ], []),
        ('09', 'Bir sonraki adım', [
            'Bütçenizi belirledikten sonra bölgeleri fiyat, aidat, sigorta ve sel bölgesi açısından mahalle raporlarında karşılaştırabilirsiniz; örneğin ' + hood('brickell', 'Brickell') + ', ' + hood('edgewater', 'Edgewater') + ', ' + hood('downtown-miami', 'Downtown Miami') + ', ' + hood('coral-gables', 'Coral Gables') + ', ' + hood('doral', 'Doral') + ', ' + hood('aventura', 'Aventura') + ', ' + hood('sunny-isles', 'Sunny Isles Beach') + ' ve ' + hood('fort-lauderdale', 'Fort Lauderdale') + '. Yeni bir binadan almayı düşünüyorsanız teslimde kredi kullanma planınızı <a href="/yeni-projeler/">yeni projeler sayfasındaki</a> ödeme takvimleriyle birlikte değerlendirin.',
        ], []),
    ]
    faq = [
        ('Yabancı olarak Amerika\'da konut kredisi alabilir miyim?', 'Evet. ABD\'de yaşamayan alıcılar için bazı bankaların "foreign national" konut kredisi programları vardır. Fannie Mae\'nin standart kuralları yalnızca ABD\'de yasal olarak bulunan daimi veya geçici oturumluları kapsadığı için (Selling Guide B2-2-02), bu krediler bankaların kendi programlarıyla verilir ve şartları bankaya göre değişir. Bu bilgi finansman tavsiyesi değildir.'),
        ('Yabancılara verilen konut kredisinde peşinat ne kadar?', 'Tek bir oran yoktur; peşinat bankaya, mülk türüne (müstakil ev veya daire), kullanım amacına ve alıcının belgelerine göre değişir ve genellikle ABD\'de yaşayan alıcılara göre daha yüksektir. Kesin oranı ancak bankanın yazılı ön onayı gösterir; birden fazla bankadan teklif alın.'),
        ('Miami\'de konut kredisi faizleri şu an ne kadar?', 'Freddie Mac\'in 3 Aralık 2026 anketine göre ABD\'de 30 yıllık sabit faizli konut kredisinin ortalaması %7,21, 15 yıllığın %6,50\'dir. Bu ortalama ABD\'de yaşayan alıcılara verilen kredileri yansıtır; yabancı uyruklulara yapılan teklifler bankaya göre farklıdır.'),
        ('Florida\'da kredi kullanınca hangi ek vergiler ödenir?', 'Florida\'da kredi senedi üzerinden her $100 borç için $0,35 belge damga vergisi (Florida DOR, GT-800014) ve borç tutarının binde 2\'si oranında tek seferlik ipotek vergisi (Fla. Stat. 199.133) ödenir. Örneğin $500.000\'lık kredide bu iki vergi toplam $2.750 eder. Bu bilgi vergi tavsiyesi değildir.'),
        ('Kondominyum dairesi için kredi neden reddedilebilir?', 'Banka alıcının yanında binayı da inceler. Fannie Mae\'nin 4 Kasım 2026 tarihli kurallarına göre güvenliği veya yapısal bütünlüğü etkileyen kritik onarım ihtiyacı olan ya da 12 ay içinde ödenmesi gereken ve daire başına $10.000\'ı aşan finanse edilmemiş onarımları olan binalar krediye uygun değildir (B4-2.1-03). Teklif vermeden önce binanın uygunluğunu bankanıza sorun.'),
    ]
    return dict(
        slug='yabanci-alici-konut-kredisi', url=url, cs=CS1,
        title='Yabancı Alıcı İçin Konut Kredisi: Miami\'de Foreign National Mortgage (2026) | Aleyna Bozoklar',
        desc='Yabancı olarak Miami\'de konut kredisi: foreign national kredileri neden farklı, bankalar neye bakar, kondominyumda bina uygunluğu, Loan Estimate ve Closing Disclosure, Florida ipotek vergileri, faiz ve kur riski; resmi kaynaklı.',
        og='Yabancı alıcı için konut kredisi (foreign national mortgage)', headline='Yabancı alıcı için konut kredisi: Miami\'de foreign national mortgage, bankaların şartları, süreç ve Florida\'daki krediye bağlı vergiler (2026)',
        crumb='Yabancı alıcı için konut kredisi', tab='Yabancı alıcı için kredi',
        h1='Yabancı alıcı için <em>konut kredisi</em>',
        lead='ABD\'de yaşamadan Miami\'de krediyle ev alınabilir mi, bankalar neye bakar, daire alırken bina neden önemlidir, süreç nasıl ilerler ve kapanışta krediye bağlı hangi vergiler ödenir? Her kural resmi kaynağıyla.',
        date_iso='2026-12-07', date='7 Aralık 2026', stats=stats, sections=sections, faq=faq,
        sources=list(CS1.values()), cta=('/mahalle-raporlari/', 'Mahalle raporlarını inceleyin'), css=[], note=NOTE_LOAN)


# ---------------------------------------------------------------- Rehber 2: LLC ile mülk almak
CS2 = pick('irs_est', 'irs_706na', 'irs_treaty', 'usc2001', 'sunbiz', 'f5472', 'boi', 'fs201')


def build_llc():
    url = BASE + '/rehberler/llc-ile-mulk-almak/'
    stats = [
        ('$60.000', 'Yabancılar için ABD veraset vergisi eşiği', 'ABD vatandaşı olmayan ve ABD\'de yerleşik olmayan bir kişinin ABD\'deki varlıkları ölüm tarihinde $60.000\'ı aşarsa veraset vergisi beyannamesi (Form 706-NA) verilmesi gerekir; eşik enflasyona endekslenmez. Kaynak: ' + link(CS2['irs_est'][1], 'IRS') + ' (Haziran 2026).'),
        ('%40', 'Veraset vergisinde en üst oran', 'ABD veraset vergisi kademelidir; $1.000.000\'ı aşan kısım %40 ile vergilenir. Yerleşik olmayan yabancılara tanınan vergi indirimi (unified credit) genellikle $13.000\'dır. Kaynak: ' + link(CS2['usc2001'][1], '26 USC 2001(c)') + ', ' + link(CS2['irs_706na'][1], 'IRS Form 706-NA talimatları') + '.'),
        ('15 ülke', 'ABD\'nin veraset vergisi anlaşmaları', 'ABD\'nin veraset ve/veya hediye vergisi anlaşması olan 15 ülke arasında Türkiye yoktur; bu nedenle Türk vatandaşlarına anlaşmaya dayalı ek muafiyet uygulanmaz. Kaynak: ' + link(CS2['irs_treaty'][1], 'IRS') + ' (Eylül 2026).'),
    ]
    sections = [
        ('01', 'Kısa cevap', [
            'Miami\'de bir mülkü şahsınız adına, bir Florida LLC\'si (limited liability company) üzerinden, yurt dışında kurulu bir şirketle veya bir trust aracılığıyla alabilirsiniz. Hangisinin uygun olduğu; mülkü kendiniz mi kullanacağınıza yoksa kiraya mı vereceğinize, krediyle mi alacağınıza, ileride satış planınıza ve özellikle mülkün mirasçılarınıza nasıl geçeceğine bağlıdır.',
            'Yabancı alıcılar için en çok gözden kaçan konu <strong>ABD veraset vergisidir</strong>: ABD\'de yerleşik olmayan bir yabancının ABD\'deki mülkleri için vergi eşiği $60.000 gibi düşük bir seviyededir ve Türkiye ile ABD arasında veraset vergisi anlaşması yoktur. Yapı seçimi bu riski doğrudan etkiler ve kapanıştan sonra değiştirmek masraflı olabilir. Bu yüzden kararı satış sözleşmesini imzalamadan önce, bir vergi danışmanı ve avukatla verin.',
        ], []),
        ('02', 'ABD veraset vergisi yabancıları nasıl etkiler?', [
            'ABD vatandaşı olmayan ve ABD\'de yerleşik olmayan bir kişi vefat ettiğinde, ABD\'de bulunan varlıkları (ABD\'deki gayrimenkuller, ABD\'deki maddi varlıklar, bazı menkul kıymetler, ABD\'deki işletmeler) ABD veraset vergisine tabi olabilir. Bu varlıkların ölüm tarihindeki değeri $60.000\'ı aşarsa vasiyeti yerine getiren kişinin IRS\'e Form 706-NA beyannamesi vermesi gerekir.',
            'Vergi kademeli oranlarla hesaplanır ve $1.000.000\'ı aşan kısım için oran %40\'tır. Yerleşik olmayan yabancıların hesaplanan vergiden düşebildiği tutar (unified credit) genellikle $13.000\'dır; ABD vatandaşlarına tanınan muafiyet ise bundan çok daha yüksektir.',
            'Bazı ülkelerin vatandaşları, ABD ile imzalanmış veraset vergisi anlaşmaları sayesinde daha yüksek bir muafiyetten yararlanabilir. IRS\'in listesindeki 15 ülke (Avustralya, Avusturya, Kanada, Danimarka, Finlandiya, Fransa, Almanya, Yunanistan, İrlanda, İtalya, Japonya, Hollanda, Güney Afrika, İsviçre ve Birleşik Krallık) arasında Türkiye yoktur. Birden fazla vatandaşlığınız varsa durumunuzu ayrıca değerlendirin.',
            'Varlığın nerede sayıldığı da önemlidir: IRS talimatlarına göre ABD\'de kurulmuş şirketlerin hisseleri ABD\'de bulunan varlık sayılır; diğer şirketlerin hisseleri ABD dışında bulunan varlık sayılır. Yapı seçeneklerindeki farkların temeli budur.',
        ], ['irs_est', 'irs_706na', 'usc2001', 'irs_treaty']),
        ('03', 'Seçenek 1: Şahsınız adına', [
            '<strong>Avantajları:</strong> En sade yapıdır. Ek bir şirket masrafı veya şirket beyannamesi yoktur. Konut kredisi seçenekleri genellikle şahıs alıcılar için daha geniştir.',
            '<strong>Dikkat edilecekler:</strong> Mülk doğrudan sizin adınıza kayıtlı olduğu için ABD veraset vergisi kapsamındadır. Vefat halinde mülkün mirasçılara geçmesi için Florida\'da ayrıca bir veraset (probate) süreci gerekebilir. Kiraya verilen mülkte kiracıdan doğabilecek sorumluluk doğrudan şahsınıza yönelir; bunun için uygun bir sorumluluk sigortası değerlendirilir.',
        ], []),
        ('04', 'Seçenek 2: Florida LLC\'si', [
            '<strong>Nedir?</strong> Florida\'da kurulan, sahiplerini şirket borçlarından ayıran bir şirket türüdür. Kurulum Florida Eyalet Bakanlığı\'na (Sunbiz) yapılan başvuruyla olur: kuruluş belgesi ücreti $100, kayıtlı temsilci (registered agent) ücreti $25, toplam $125. Her yıl yıllık rapor verilir; ücret $138,75\'tir ve 1 Mayıs\'tan sonra verilen raporlarda $400 gecikme ücretiyle $538,75\'e çıkar.',
            '<strong>Vergi açısından:</strong> Tek ortaklı bir LLC, ABD gelir vergisi açısından çoğunlukla sahibinden ayrı bir vergi mükellefi sayılmaz ("disregarded entity"); kira geliri sahibin beyannamesinde gösterilir. Ancak sahibi yabancı olan tek ortaklı LLC\'ler için IRS her yıl Form 5472 ve şekli bir Form 1120 verilmesini ister. Bu yükümlülük gelir olmasa bile şirkete sermaye koymak gibi işlemlerle doğabilir; zamanında ve eksiksiz verilmemesinin cezası vergi yılı başına $25.000\'dır. Şirket için IRS\'ten işveren kimlik numarası (EIN) alınır.',
            '<strong>Veraset vergisi açısından:</strong> LLC, sahiplerini sorumluluktan korumaya yardımcı olur ve vefat halinde Florida\'daki veraset sürecini kolaylaştırabilir. Ancak tek ortaklı bir ABD LLC\'si, ABD veraset vergisi açısından kendi başına bir çözüm sayılmamalıdır: ABD\'de kurulu bir şirket olduğu ve vergi açısından çoğunlukla sahibinden ayrı sayılmadığı için, mülkün ABD veraset vergisi kapsamında kalma riski vardır. Sonuç, yapının ayrıntılarına göre değişir.',
            '<strong>Bildirim yükümlülüğü:</strong> FinCEN\'in 11 Ağustos 2026 tarihli nihai kuralıyla ABD\'de kurulan şirketlerin gerçek faydalanıcı (BOI) bildirimi yapma yükümlülüğü kaldırılmıştır. Yabancı ülkede kurulup ABD\'de bir eyalete kayıt yaptıran şirketler için bildirim yükümlülüğü devam eder.',
            '<strong>Kredi:</strong> Bir LLC adına alımda konut kredisi seçenekleri daralır; bankalar genellikle ticari amaçlı kredi programları sunar ve tüketici kredilerindeki bazı açıklama kuralları bu kredilerde uygulanmaz. Ayrıntılar <a href="/rehberler/yabanci-alici-konut-kredisi/">yabancı alıcı için konut kredisi rehberinde</a>.',
        ], ['sunbiz', 'f5472', 'boi']),
        ('05', 'Seçenek 3: Yabancı şirket veya trust', [
            'IRS talimatlarına göre ABD dışında kurulmuş bir şirketin hisseleri ABD dışında bulunan varlık sayılır. Bu nedenle bazı yabancı alıcılar ABD veraset vergisi riskini azaltmak için mülkü, yurt dışında kurulmuş bir şirketin sahip olduğu bir yapı üzerinden alır. Bu tür yapılar ise farklı gelir vergisi sonuçları (örneğin satışta şirket düzeyinde vergi), kurulum ve yıllık bakım masrafları ve Türkiye\'deki vergi yükümlülükleri açısından ayrıca değerlendirilmelidir. Yabancı ülkede kurulup ABD\'de kayıt yaptıran şirketlerin FinCEN bildirim yükümlülüğü devam eder.',
            'Trust yapıları da mirasın planlanmasında kullanılır; vergi sonuçları trust\'ın türüne, kimin kurduğuna ve kimin yararlandığına göre değişir. Bu seçenekler mutlaka uluslararası vergi konusunda deneyimli bir danışmanla, ABD ve Türkiye tarafı birlikte düşünülerek kurulmalıdır.',
        ], ['irs_706na', 'boi']),
        ('06', 'Mülkü sonradan şirkete devretmek', [
            'Kapanıştan sonra mülkü şahsınızdan bir şirkete devretmek mümkündür, ancak ek maliyet ve riskler doğurabilir. Florida\'da tapu devrinde damga vergisi bedel üzerinden hesaplanır ve yasaya göre bedele mülk üzerindeki ipotek tutarı da dahildir; yani krediyle alınmış bir mülkü şirkete devretmek, kalan borç üzerinden damga vergisi doğurabilir. Bedelsiz devredilen mülklerde, devredenin şirketteki payı devirden sonraki 3 yıl içinde bedel karşılığı satılırsa bu satış da vergilendirilir.',
            'Bunlara ek olarak, kredi sözleşmenizdeki devir yasağı maddesi, tapu sigortası poliçenizin yeni malik için geçerliliği ve konut sigortası poliçesinin adı da kontrol edilmelidir. Bu nedenle yapıyı satın almadan önce belirlemek, sonradan değiştirmekten genellikle daha az masraflıdır.',
        ], ['fs201']),
        ('07', 'Karar vermeden önce sorulacak sorular', [
            '1. Mülkü kendiniz mi kullanacaksınız, kiraya mı vereceksiniz? Kira geliri bekleniyorsa net getiriyi <a href="/yatirim/">yatırım hesaplayıcısıyla</a> hesaplayın.',
            '2. Krediyle mi, nakit mi alacaksınız? Şirket adına alımda kredi seçenekleri nelerdir?',
            '3. Vefat halinde mülkün mirasçılara geçişi nasıl olacak; ABD veraset vergisi riski hangi yapıda ne kadar?',
            '4. Yapının yıllık maliyeti nedir (Sunbiz yıllık raporu, kayıtlı temsilci, Form 5472 ve 1120, muhasebe)?',
            '5. İleride satışta hangi vergiler doğar (ABD gelir vergisi, FIRPTA kesintisi, şirket düzeyinde vergi) ve Türkiye\'de nasıl beyan edilir?',
            '6. Satış sözleşmesindeki alıcı adı: Sözleşmeyi şahsınız adına imzalayıp kapanışta şirkete devretmek mümkün mü? Bunu sözleşme imzalanmadan önce avukatınıza sorun.',
        ], []),
        ('08', 'Bir sonraki adım', [
            'Yapıya karar verdikten sonra bölgeleri fiyat, aidat, sigorta ve kiralama kuralları açısından mahalle raporlarında karşılaştırabilirsiniz; örneğin ' + hood('brickell', 'Brickell') + ', ' + hood('edgewater', 'Edgewater') + ', ' + hood('south-beach', 'South Beach') + ', ' + hood('sunny-isles', 'Sunny Isles Beach') + ', ' + hood('coconut-grove', 'Coconut Grove') + ', ' + hood('key-biscayne', 'Key Biscayne') + ' ve ' + hood('hollywood', 'Hollywood') + '. Kiralık yatırım düşünüyorsanız binanın kiralama kurallarını <a href="/yeni-projeler/">yeni projeler sayfasında</a> ve mahalle raporlarında kontrol edin.',
        ], []),
    ]
    faq = [
        ('Yabancılar Miami\'de evi LLC ile almalı mı?', 'Tek bir doğru cevap yoktur. LLC sorumluluğu sınırlamaya ve Florida\'daki veraset sürecini kolaylaştırmaya yardımcı olabilir, ancak sahibi yabancı olan tek ortaklı LLC\'ler için her yıl IRS\'e Form 5472 verilmesi gerekir ve tek ortaklı bir ABD LLC\'si ABD veraset vergisi riskini kendi başına ortadan kaldırmayabilir. Karar; kullanım amacına, finansmana ve miras planına göre bir vergi danışmanı ve avukatla verilmelidir. Bu bilgi hukuk veya vergi tavsiyesi değildir.'),
        ('Türk vatandaşı Miami\'deki evi için ABD veraset vergisi öder mi?', 'Ödeyebilir. ABD vatandaşı olmayan ve ABD\'de yerleşik olmayan kişilerin ABD\'deki varlıkları $60.000\'ı aşarsa Form 706-NA beyannamesi gerekir (IRS, Haziran 2026). Vergi kademelidir ve $1.000.000\'ı aşan kısım için oran %40\'tır (26 USC 2001(c)). Türkiye, ABD\'nin veraset vergisi anlaşması olan 15 ülke arasında değildir (IRS, Eylül 2026). Bu bilgi vergi tavsiyesi değildir.'),
        ('Florida\'da LLC kurmak ne kadar tutar?', 'Florida Eyalet Bakanlığı (Sunbiz) ücretlerine göre kuruluş $125\'tir ($100 kuruluş belgesi + $25 kayıtlı temsilci). Yıllık rapor ücreti $138,75\'tir; 1 Mayıs\'tan sonra verilen raporlarda $538,75 olur. Avukat, kayıtlı temsilci hizmeti ve muhasebe ücretleri bunlardan ayrıdır.'),
        ('Form 5472 nedir, kimler vermek zorundadır?', 'Sahibi yabancı olan tek ortaklı ABD LLC\'leri, şirketle sahibi arasındaki işlemleri bildirmek için her yıl IRS\'e Form 5472 ve şekli bir Form 1120 verir. Yükümlülük gelir olmasa bile sermaye koyma gibi işlemlerle doğabilir; zamanında ve eksiksiz verilmemesinin cezası vergi yılı başına $25.000\'dır (CPA Practice Advisor, Ağustos 2026). Bu bilgi vergi tavsiyesi değildir.'),
        ('Florida LLC\'leri FinCEN\'e gerçek faydalanıcı bildirimi yapmalı mı?', 'FinCEN\'in 11 Ağustos 2026 tarihli nihai kuralına göre ABD\'de kurulan şirketlerin gerçek faydalanıcı (BOI) bildirimi yapma yükümlülüğü yoktur. Yabancı ülkede kurulup ABD\'de bir eyalete kayıt yaptıran şirketler ise bildirim yapmaya devam eder.'),
    ]
    return dict(
        slug='llc-ile-mulk-almak', url=url, cs=CS2,
        title='LLC ile Mülk Almak: ABD Veraset Vergisi ve Yapı Seçenekleri (2026) | Aleyna Bozoklar',
        desc='Yabancı olarak Miami\'de mülkü şahıs, Florida LLC\'si, yabancı şirket veya trust ile almak: ABD veraset vergisi ($60.000 eşiği, %40 üst oran), Türkiye\'nin anlaşma durumu, LLC masrafları, Form 5472 ve sonradan devir; resmi kaynaklı.',
        og='LLC ile mülk almak: veraset vergisi ve yapı seçenekleri', headline='LLC ile mülk almak: yabancı alıcılar için ABD veraset vergisi, Florida LLC\'si, yabancı şirket ve trust seçenekleri (2026)',
        crumb='LLC ile mülk almak', tab='LLC ile mülk almak',
        h1='LLC ile mülk almak: <em>veraset vergisi ve yapı seçenekleri</em>',
        lead='Mülkü kendi adınıza mı, bir Florida LLC\'siyle mi, yoksa başka bir yapıyla mı almalısınız? ABD veraset vergisi yabancıları nasıl etkiler, LLC\'nin yıllık yükümlülükleri nelerdir ve yapıyı sonradan değiştirmek neye mal olur? Her kural resmi kaynağıyla.',
        date_iso='2026-12-07', date='7 Aralık 2026', stats=stats, sections=sections, faq=faq,
        sources=list(CS2.values()), cta=('/mahalle-raporlari/', 'Mahalle raporlarını inceleyin'), css=[], note=NOTE_LLC)


GUIDES = [build_loan, build_llc]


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
