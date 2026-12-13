# Küçük bir dil modeli uzman bileşenlerden gelen kanıtı güvenilir biçimde kullanabilir mi?

## Bilimsel amaç

Bu araştırmada yerelde çalışan küçük bir dil modelinin, uzman bileşenlerden gelen bilgiyi kendi kararlarında kullanmayı öğrenip öğrenemeyeceği incelendi. Temel soru, kanıta erişimdeki ve iç karar puanlarındaki artışın eğitim dışında tutulan görevlerde doğal biçimde üretilen tam yanıtlara yansıyıp yansımadığıydı. Ayrıca öğrenilmiş bir sistemin, denetimli bileşen arızalarında toparlanmaya katkısı araştırıldı.

## Sınanan hipotezler

- Öğrenilmiş koordinasyon kanıt kaynaklarının seçimini, zamanlamasını ve yeniden kullanımını iyileştirebilir. Model bu kanıtlarla daha doğru kararlar verebilir.
- Kanıt sunumunu değiştirmek ve modeli bağlantılarıyla birlikte eğitmek, var olan becerileri düşürmeden yeni kanıtların kullanımını iyileştirebilir.
- Güncel kanıtlar, rakip yorumların karşılaştırılması ve geçmiş örneklerden çıkarılan dersler, çelişkileri çözmeye ve belirsizliği ifade etmeye katkı sağlayabilir.
- Ortak bir iletişim biçimi görülmemiş bilgi birleşimlerine genellenebilir. Birden çok kaynağın eş zamanlı girdisi birbirinin etkisini azaltabilir. Bu iki olasılık ayrı değerlendirildi.
- Öğrenilmiş bir kurtarma talebi, kontrollü arızadan sonra bileşenlerin tekrar çalışmasına katkı sağlayabilir. Öğrenilmiş talep, yetkili yeniden başlatma ve geri dönen bileşenin sonraki kurtarmaya katkısı ayrı ölçüldü.

## Deney kapsamı ve ölçümler

Program, arşiv incelemesini, kontrollü sentetik pilotları ve yerel dil modeli sınavlarını bir araya getirdi. Görevler kaynak seçimi ve bilgi getirme, aynı soru için kanıtın değiştirilmesi, çelişkili veya eksik kanıtlar ve doğal Türkçe yanıt üretimini kapsadı. Dondurulmuş referanslar, farklı eğitim kolları, rehberli ortak eğitim ve bağlantıların ayrı ayrı kapatıldığı koşullar karşılaştırıldı. Bazı sınavlarda bağımsız eğitim tekrarları kullanıldı. Kurallı medya üretimi, ses ve benzetimli sahne yönetimi dar kapsamlı pilotlarda incelendi. Her deney kendi paydası ve puanlama ölçütüyle değerlendirildi.

## Sonuçlar

| Çalışma | Gözlem |
| --- | --- |
| Tarihsel kanıt aktarımı | İlk yanıt tokenındaki doğruluk 65/204’ten 189/204’e çıktı. Önceden seçilen 15 İngilizce soruluk ayrı alt kümede tam yanıt doğruluğu 5/15’ten 13/15’e yükseldi. 14 tarihsel iletişim vakasında iki koşul da 0/14 kaldı. Arşivdeki bu sonuçlar farklı bir değerlendirmeye aittir. |
| Kontrollü bütünleşme pilotları | Bir sentetik sınavda öğrenilmiş bağlantılar 56/56, deterministik referans da 56/56 aldı. Dışarıda puanlanan kararları kullanan sınırlı prototip ayrı bir sınavda 11/16’dan 14/16’ya çıktı. Üç iç bütünleşme yaklaşımı, görülmemiş görevlerde 3/16 ile o sınavın model referansına eşit kaldı. |
| Ortak ve rehberli eğitim | Değiştirilmemiş model yeni görevlerde 3/16, eski görevlerde 11/16 aldı. Ortak eğitim kolu sırasıyla 4/16 ve 5/16’ya ulaştı. Rehberlik kademeli kaldırıldığında sonuçlar 2/16 ve 6/16 oldu. Sekiz kanıt değişimi çiftinin hiçbirinde bu koşullar her iki yanıtı da doğru vermedi. |
| Öğrenilmiş bilgi getirme ve iç karşılaştırma | Dar kapsamlı bir sınavda doğru rota 32/32 ve yeniden sorgulama 16/16 oldu. İlgili 30 vakalık sınavda sunulmuş adaylar arasından yapılan iç seçim 29/30 verdi. Önceki örneklerden gelen kanıt kapatılınca bu değer 25/30’a düştü. Ayrı bir 12 vakalık müdahalede kanıt değişince iç seçim 10/12 vakada değişti. Doğal üretimin ilk tokenı hiçbir vakada değişmedi (0/12). |
| Kararın gözden geçirilmesi, geçmiş dersler ve anlamsal uyarlama | Tek bir belirsizlik vakasında üç tekrarda karar beklenen yönde değişti. Sonraki bir sınavda iki bağımsız koşu, ilk tokenda 2/18 ve kısa gerekçeli yanıtta 0/6 aldı. Geçmiş dersleri aktarmanın ve temsilleri uyumlu hâle getirmenin diğer yolları da sınanan koşullarda 0/6 doğru gerekçeli yanıt verdi. |
| Ortak iletişim ve çelişkili kanıt | Eğitim dışında tutulan bir birleşim sınavında öğrenilmiş iletişim, değerlendirilen varyantlarda 0/27 doğru bilgi getirme adımı verdi. Yapılandırılmış bir Türkçe iletişim koşulu, ilgili sınavlarında 18/18 doğru sorgu ve 4/6 doğru doğal sözcük üretti. Sonraki ortak kanıt sınavında bağımsız eğitilen iki koşul da Türkçe sınavda 1/18, iki kararın da doğru olması gereken değişen kanıt çiftlerinde 0/9 aldı. Ayrı bir eğitim karşılaştırmasında gözlenen en iyi sonuç 4/24 doğal karar ve 0/9 doğru çiftti. |
| Koordinasyon ve girişim | İncelenen sistemde koordinasyonun bir darboğaz olabileceği kısmen desteklendi. Eş zamanlı sinyal girişimi hipotezi için kanıt yetersiz kaldı. Sıra ve zamanlama bazı çıktıları değiştirdi. Küçük kontrollü karşılaştırmada tam yanıt doğruluğu tutarlı biçimde artmadı. |
| Son iletişim karşılaştırması | Referans 3/12 doğru tam yanıt verdi. İki alternatifin eğitim öncesi sonuçları 1/12 ve 0/12 idi. Eğitimden sonraki iki bağımsız koşuda ilk alternatif 0/12 ve 0/12, ikincisi 1/12 ve 0/12 aldı. İkisi de paralel istek yürüttü. İki kanıt değişimi çiftinin hiçbirinde alternatifler her iki koşul için de doğru yanıt üretemedi. Ölçülen koşullarda medyan uçtan uca süre eşlenmiş referansta yaklaşık 36 saniye, ilk alternatifte 86 saniye, ikincide 42–50 saniyeydi. |
| Arızadan toparlanma ve çoklu ortam pilotları | Yetkili zincirleme kurtarma pilotu, öğrenilmiş taleple 4/4 ve geleneksel yeniden başlatmayla 4/4 tamamlandı. Geri dönen bileşenin katkısı kapatıldığında sonuç 4/4 kaldı. Medya ve sahne benzetiminde sınırlı, kurallı davranışlar gözlendi. Genel medya üretimi, gerçek zamanlı konuşma ve tam çoklu ortam bütünleşmesi doğrulanmadı. |

## Bilimsel çıkarımlar ve sınırlamalar

Öğrenilmiş bileşenler bilgi getirmeye nedensel katkı sağlayabildi ve tekil vakalarda doğal üretimi etkiledi. Sınanan koşullarda yüksek rota doğruluğu ve güçlü iç aday puanları, kanıta duyarlı doğru tam yanıtı güvenilir biçimde öngörmedi. En yüksek tarihsel kazanımlar kendi görevleri ve ölçümleriyle sınırlıydı. Bazı eğitim kollarındaki eski görev gerilemeleri genel iyileşme iddiasını sınırlar. Son karşılaştırmada referans önde kaldı ve hiçbir deneysel koşul doğal kararlar için kabul ölçütlerini karşılamadı.

Eğitim dışında tutulan bazı kümeler küçüktü ve sentetik ya da dar kapsamlı görevlerden oluşuyordu. İstemler, dil, puanlama ve model koşulları arasındaki farklar nedeniyle sınav puanları bir araya getirilmemelidir. İlk token, iç aday seçimi ve tam yanıt farklı soruları yanıtlar. Çıktı biçimi ve uzunluğu bazı ölçümleri etkiledi. Müşteri ölçeğinde kapasite, diller arası geniş genelleme ve üretime hazır olma doğrulanmadı. Bu rapor, toplulaştırılmış bilimsel sonuçların sınırlı bir kamu paylaşımıdır. Bağımsız yeniden uygulama için gerekli malzemeleri içermez.
