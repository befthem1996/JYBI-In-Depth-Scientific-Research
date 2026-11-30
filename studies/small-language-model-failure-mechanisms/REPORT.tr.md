# Küçük dil modellerinde istem yankısı ve davranış çöküşü

**Sürüm 0.1.0 · arşiv kanıtı içeride doğrulandı · bağımsız tekrar bekleniyor.** Deneyler Kasım 2026’da yürütüldü. Temel mekanizma deneyleri kamuya açık Qwen2.5-Coder-1.5B-Instruct kontrol noktasını kullanıyor. Keşif vakaları, sonucu bilinen tekrar doğrulamaları ve bağımsız sınav kümeleri farklı amaçlar taşıyor. Her sayı kendi deneyinin ölçütü ve paydasıyla okunmalıdır.

> **0.1.1 denetim notu:** Tarihsel rapor korunmuştur. Yayımlanan sayısal kayıt ayrıca denetlenmiştir; bu, bağımsız model tekrarı değildir. Kronoloji ve model taramaları, vaka düzeyinde ham kayıtları pakette bulunmayan arşiv gözlemlerini de özetler. [Düzeltmeler](CORRECTIONS.md).

## Özet

Talimat yankısını, ilgisiz sembolleri, noktalama döngülerini, erken EOS’u ve eksik cevapları araştırdık. Tekrar cezası, ham logitler sabitken seçenek kümesi dışı cevap üretti. Yalnız olumsuz düşük rütbeli eğitim, son katmanların residual akışında ortak bir yön oluşturdu. Bu yönün aktarımı virgül çöküşünü yeniden üretti. Yönü çıkarmak saf virgül döngüsünü kırdı, fakat doğru cevapları geri getirmedi. İzole ağırlık eğitimi çöküşü kısmen onardı ve bazı beceri kontrollerini geri kazandırdı. Bağımsız iletişim sınavında genel onarım doğrulanmadı.

## 1. Kronoloji

| Dönem | Soru ve yöntem | Sonuç ve kanıt durumu |
|---|---|---|
| 21–26 Kasım | Zaman aşımı, biçim bakımından eşdeğer görünen test kolları, ham çıktı ve puanlanan metin, şablona bağlı yankı ayrıldı. | İlk başarısızlıkların bir kısmı ölçüm kusuruydu. Benzerlik eşiğine dayalı denemeler ve tarihsel sistem bağlamlı yanıtlar sınırlı arka plan kanıtıdır. Bu koşulların istem ve görev kayıtları paket dışında. |
| 27 Kasım | Dondurulmuş kamuya açık modelde iletişim ve meşru kopya, istem değişikliği ve düşük rütbeli eğitimle sınandı. Kamuya açık Base ve Instruct ağırlıkları projeksiyon normları ve SVD ile karşılaştırıldı. | Sekiz iletişim vakasında taban 0/8 doğru ve 6/8 yankı benzeri hata verdi. İlk adaptör bu hataları 2/8’e indirdi, tam doğruluk 0/8 kaldı. Statik farklar devre nedenselliği kurmadı. |
| 27–28 Kasım | Model ölçeği, kopya başlıkları, eşlenmiş kontroller ve kısa rehabilitasyon. | Ölçek karşılaştırmalarında eğitim, tokenizer ve biçim de değişti. İki dört başlıklı müdahale keşifte otomatik işareti azalttı. Bağımsız elle incelenen vakalarda üç kol da 3/6 yankı ve 0/6 tam doğru verdi. Geniş beceri sınavında birinci müdahale 17/96’dan 15/96’ya geriledi. |
| 28 Kasım | Kademeli ve karışık kopya müfredatı, kopyayı tanıma ve uygulama, kavramsal eğitim, residual zamanlaması, bileşen yer ve bağlantı değişiklikleri. | Yeni iletişim taban 2/12, kademeli 3/12, karışık 2/12. Yeni birebir alıntı 1/6, 3/6 ve 2/6. Kavramsal pilotta taban 23/61, iki eğitim kolu 22/61. Çoğu nedensel müdahale başarıyı değiştirmedi. Tam blok sırası değişimi 6/18’den 7/18’e çıkarken rol altkümesindeki yankı 1/8’den 3/8’e yükseldi. |
| 28–29 Kasım | Kamuya açık Base ve Instruct sürümleri iki istem şablonunda eşlendi. Kaynak bağlama, iş sırası ve iletişim eğitimi değiştirildi. | Instruct ve ChatML 4/12 doğru, 0/12 yankı. Düz tamamlama 0/12 doğru, 2/12 yankı. Base ve ChatML 1/12 doğru, 7/12 yankı. Base ve düz tamamlama 5/12 doğru, 0/12 yankı. Eğitim farkı istem biçiminden bağımsız okunamaz. |
| 29 Kasım | İç seçim, üretim işlemcisi, EOS ve açıklama ayrıldı. Bağlam, etiket ve residual aktarımı karşılaştırıldı. | Gözlenen 12 erken bitişte ham EOS zaten birinciydi. Eşlenmiş donörle ilk etiket 3/3 seçili vakada değişti. Doğru cevaba göre seçilmemiş donörle sekiz yeni vakada ilk token değişmedi ve 0/8 tamamlanmış doğru karşılaştırma elde edildi. |
| 30 Kasım | Olumlu, olumsuz, birleşik kayıp ve eğitim sırası. Greedy çalışma durumu, istem anlatımı ve dil karşılaştırması. | Uyarlanmış eğitim sınırlı sınavda 8/32’den 16/32’ye çıktı. Yalnız olumsuz kol 0/32 ve virgül döngüsü verdi. Ayrı otomatik sınavda önce olumlu sonra olumsuz 0/16, ters sıra 6/16 oldu. Ardışık kollar 48, birleşik kollar 24 optimizer adımı kullandı. |
| 30 Kasım | Yalnız olumsuz eğitimin adım izi, temsil yönü aktarımı, kopya ve EOS kontrolleri ve dört yeni ağırlık kolu. | Tarihsel tekrarda 24 adaptör tensörü birebir eşleşti. İleri yön aktarımı virgül çöküşünü yeniden üretti. Ağırlık onarımı bazı kontrolleri geri getirdi, yeni iletişim 0/8’de kaldı. |

Ayrı 48 vakalık Base pilotunda taban 1/48 doğru ve 10/48 yankı verdi. Doğrudan yanıt eğitimi 3/48 doğru ve 3/48 yankı, doğal iletişim eğitimi 4/48 doğru ve 5/48 yankı, koşul ayrımı eğitimi 3/48 doğru ve 2/48 yankı verdi. Çok sayıda üretim token sınırına ulaştı. Sağlıklı iletişim eğitiminin yankı ürettiği hipotezi bu koşullarda doğrulanmadı. Kaynak ve sıra pilotunda eksik alanlar ve biçim hataları görüldü. Hataların tamamını işlem sırası açıklamadı.

## 2. Ölçütler

Talimat yankısı, işi yapmak yerine iş emrinin metnini yeniden üretmektir. Meşru alıntı, kodun korunması, olgudan yararlanma ve kaynak metni istemsiz sürdürme ayrı olaylardır. Üretilen bölüm dolgulu istem genişliğinden sonra başlar. Ham skorlar üretim işlemcisi öncesindedir. Doğal EOS, cevabın tamamlanması ve token sınırı ayrı kaydedilir. Ara katmandaki sözcük izdüşümü yerelleştirmeyi destekler. Tek başına bilginin kullanıldığını kanıtlamaz.

Kümeler küçük ve bazı vakalar aynı senaryo ailesinden. Çapraz dil tablosu tek değerlendiricinin arşivlenmiş kararlarını kullanır. Son onarım tablosunda vaka özelinde kurallar, yapılandırılmış sınamalar ve elle inceleme birlikte kullanıldı. Kod kontrolü beklenen işleve ait AST yapısını denetledi. Bu kontroller geniş beceri ölçümü olarak değerlendirilmemeli.

## 3. Çalışma zamanında sembol ve erken EOS

Aynı 24 X/Z koşulunda tekrar cezası 1,1’den 1,0’a alınınca Y ile başlayan cevap 15/24’ten 0/24’e indi ve doğru seçim 7/24’ten 18/24’e çıktı. Bu 15 cevabın dokuzu yalnız Y, altısı ise Y ile başlayıp başka metin içeren cevaptı. Daha önce Y ürettiği bilinen altı vaka tekrar çalıştırıldı. İki koşulda da ilk ham skor özetleri 6/6 aynıydı. 1,1 koşulunda istemdeki X ve Z cezalandırılınca Y birinci sıraya çıktı. Seçili altküme genel sıklık tahmini değildir. Tarihsel 14 iletişim vakası iki katsayıda da 0/14 kaldı. Operatif talimat yankısı 1,1’de 1/14, 1,0’da 7/14 oldu. [Tarihsel etiketler ve ham/işlenmiş skorlar](data/symbols.json)

Ayrı bir Türkçe birebir kopyalama örneğinde doğru kaynak 86475 (“Ye”) tokenıyla başlıyor. Saf ve adapte modeller ceza 1,0’da da ilk olarak 56 (“Y”) üretti. Y’nin ham olasılığı yaklaşık %33,0 ve %33,9’du. Doğru ilk token tanı amacıyla verilince adapte kol metni tamamladı, saf kol kelimeyi tamamladıktan sonra erken durdu. Bu deney tarihsel X/Z’ye uygulanan işlemci etkisinden ayrıdır. [Sözcük varyantları](data/copy-symbols.json)

Denetlenen bağımsız greedy sorgularda parametre veya etkili matris sürüklenmesi görülmedi. Toplu hesap değişikliği küçük FP32 farkı üretti ve test edilen tokenlar değişmedi. Önbellek açıkça bir sorgudan diğerine taşındığında logitler, tokenizer arka ucu doğrudan yeniden kullanıldığında dolgu değişebildi. Sonuçlar ölçülen yapılandırmalarla sınırlıdır.

## 4. Dil, anlatım ve istemsiz kopyalama

Aynı adaptörle üç Türkçe ifade panelinde tam doğru cevap sırasıyla 0/14, 1/14 ve 2/14 oldu. Son panelde dilbilgisiyle birlikte bağlam ve kimi kısıtlar değişti. Dört koşul ayrı ayrı 14 Türkçe–İngilizce eş görevle ölçüldü.

| Kol ve dil | Tam | Kısmi | Başarısız | Açık yankı | Döngü | Doğal EOS |
|---|---:|---:|---:|---:|---:|---:|
| Saf, Türkçe | 0 | 12 | 2 | 4 | 2 | 11 |
| Saf, İngilizce | 4 | 10 | 0 | 0 | 0 | 7 |
| Adapte, Türkçe | 2 | 7 | 5 | 0 | 4 | 9 |
| Adapte, İngilizce | 3 | 11 | 0 | 0 | 0 | 8 |

Görünen metin birebir aynı kalırken rol sözcüğünün token bölünmesini değiştirmek 1/4, ilgisiz sözcüğü bölmek 2/4 cevabı değiştirdi. Hiçbirinde tam doğruluk geri gelmedi. Üç istem tokenını önek olarak vermek saf modelde dört Türkçe ve dört İngilizce vakadan üçer tanesinde ardından en az sekiz istem tokenının serbest kopyalanmasını tetikledi. Adapte kolda aynı sayılar Türkçede 1/4, İngilizcede 4/4’tü. Bazı dikkat başlıklarının keşifteki kopya freni etkisi bağımsız görevlerde zayıfladı. Genel bir fren veya onarım doğrulanmadı. [56 vakanın dil ve başarı kayıtları](data/bilingual-outcomes.jsonl) · [Anlatım paneli](data/phrasing-comparison.json) · [Kopyalama sondaları](data/copy-probe-summary.json)

## 5. Virgül çöküşünün nedensel sınaması

Yalnız olumsuz kolda son üç bloğun Q, V, O ve MLP down projeksiyonlarına rütbe sekiz ile toplam 442.368 parametre uyarlandı. 96 güncellemede 14 seçili sentetik dizi kullanıldı. Başlangıç dahil 97 adımın her birinde 12 konumda logit ölçüldü. Virgül başlangıçta düşük sıralıydı. Doğal ilk cevap tokenında iki Türkçe istemde 14 ve 15, İngilizce eşlerinde 20 ve 21. adımda birinci oldu. 96. adımda ortalama örnek entropisi 3,321 nat’tan 0,0117 nat’a düştü. Geçerli cevap tokenları ve tamamlanmış yanıtlardaki EOS da bastırılabildi.

Son residual fark yönü iki keşif isteminin altı konumunda hesaplandı. Taban modelde bağımsız 15 konumdan hiçbirinde virgül birinci değildi. Çeyrek, yarım ve tam dozda 12/15, 15/15 ve 15/15 oldu. Etkisiz ve eş normlu kontrollerde 0/15 kaldı. Yarım doz, sekiz bağımsız tam üretimin her birinde 72 virgül oluşturdu. Eş normlu kontroller başka döngüler de oluşturdu. Yönü çıkarmak sekiz cevabın tümünde saf virgül dizisini kırdı, ancak tam doğruluk 0/8 kaldı. Virgülün geçici engellenmesi üretimi başka sembol ve hece döngülerine yöneltti. [Eğitim ayarları ve çizelge](data/negative-recipe.json) · [Adım adım skorlar](data/negative-trajectory.jsonl) · [Yön ve kontroller](data/direction-probes.json)

Eksik teslimat mesajından sonra model, ayrı bir soruda söyleyebildiği imzalı makbuz bilgisini belirtmeden %98,55 ham EOS olasılığına ulaştı. İki blokta devam yönü müdahalesi bu olasılığı yaklaşık %0,02’ye düşürdü ve virgül döngüsüne yol açtı. Bu yönün C çöküş yönüyle son bloktaki kosinüs benzerliği yaklaşık 0,018’di. Ayrı müdahalelerin aynı görünür belirtiyi oluşturabildiği görüldü. [EOS ölçümleri](data/eos-probes.json) · [Katman geometrisi](data/layer-geometry.json)

## 6. Ağırlık onarımı ve regresyon

Üretimde aktivasyon aktarımı veya çıktı filtresi kullanılmadı. Her katsayı için 26 vakada sekiz yeni iletişim, on tarihsel iletişim ve sekiz beceri kontrolü yer aldı.

| Kol | Tam doğru, 1,0 | Tam doğru, 1,1 | Her katsayıda üç meşru kopya/alıntı kontrolü |
|---|---:|---:|---:|
| A, saf | 8/26 | 4/26 | 2, 2 |
| F, koruyucu tekrar eğitimi | 9/26 | 5/26 | 2, 2 |
| C, yalnız olumsuz | 0/26 | 0/26 | 0, 0 |
| S, yalnız olumlu | 6/26 | 5/26 | 2, 2 |
| P, olumlu ve olumsuz | 4/26 | 5/26 | 0, 0 |
| M, P ve yön düzenlileştirmesi | 4/26 | 5/26 | 0, 0 |
| R, C’den yön düzenlileştirmeli eğitim | 4/26 | 5/26 | 1, 1 |

R’de noktalama baskınlığı her iki katsayıda 26/26’dan 0/26’ya indi. İngilizce kopyalama, aritmetik, mantık ve kod kontrollerinde kısmi geri kazanım oldu. Her iki katsayıda da tüm kollar yeni sekiz iletişim görevinde 0/8 kaldı. R’de 1,1 ile iki başka tekrar döngüsü oluştu. R, 1,0 koşulunda saf modelin altındaydı. Yardımcı hedefin incelendiği ayrı keşif denemesinde hem yardımcı hedefli hem doğrudan gözetimli kol yeni iletişimde 3/8 verdi. Yardımcı hedefin üstünlüğü gösterilmedi. [Vaka bazında ölçümler](data/outcomes.jsonl)

## 7. İddianın sınırı ve yeniden üretim

Son residual yönü, tek bir eğitim yapılandırmasında görülen virgül çöküşünü açıklıyor. Diğer kusurlar için ortak mekanizma, model boyutu eşiği veya genellenebilir onarım doğrulanmadı. Hangi eğitim ve başlangıç koşullarında virgülün öne çıktığını genellemek ayrı tohum ve model aileleri gerektirir. İletişim onarımı, kaynak ve rol bilgisini doğru taşıyan eksiksiz cevaplar ile meşru kopya ve EOS’un birlikte korunmasını gerektirir.

Paket sayısal denetim, bağımsız tekrar kodu, kamuya açık model dosyası özetleri ve negatif-only eğitim sırasını içeriyor. 0.1.1 sürümündeki yeni sentetik deneme girdileri tarihsel girdiler değildir. Bölüm 3–4’teki zorlanmış ilk-token devamı ve en az sekiz ek token kopyalama sayıları arşiv gözlemleridir; yayımlanan özet ve varyant dosyalarından bu ayrıntılar bağımsız olarak hesaplanamaz. Tarihsel adaptör ağırlıkları, tam aktivasyon tensörleri ve birebir istem, referans ve cevap metinleri paket dışında. Sayısal kanıt çevrimdışı denetlenebilir. Model tekrarı için ayrı hak denetiminden geçmiş yerel girdiler gerekir. İlk tarihsel tekrarda önceden üretilmiş dondurulmuş girdiler ve farklı toplu hesap kullanıldı. Bağımsız kod girdileri yeniden hesaplıyor. Bit düzeyinde eşleşme iddiası yok. 0.1.0 yayın hazırlığı sırasında yeni model üretimi veya eğitimi çalıştırılmadı. 0.1.1 düzeltmesinde yeni sentetik girdilerle sınırlı gerçek-model çalıştırma testi yapıldı; bu tarihsel deneyin kanıtı değildir. [Yeniden üretim](REPRODUCE.tr.md) · [Kaynaklar ve literatür karşılaştırması](REFERENCES.md)
