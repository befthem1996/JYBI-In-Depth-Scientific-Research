# Yeniden üretim

## Yayımlanan sayısal kanıtı doğrulama

Çalışma dizininde standart Python kütüphanesiyle aşağıdaki komutları çalıştırın. Model yüklemeden ve ağa bağlanmadan temel sayıları, tekrar cezası aritmetiğini, çöküş adımlarını, müdahaleleri ve onarım paydalarını doğrular.

```sh
sha256sum -c SHA256SUMS
python3 -B reproduction/verify.py
python3 -B reproduction/test_runner.py
```

## Yerel girdilerle bağımsız model denemesi

İsteğe bağlı model kodu sabitlenmiş resmî Qwen sürümünü destekler. Tarihsel ortam Python 3.12, PyTorch 2.15.0+cpu, Transformers 4.57.6, FP32 CPU, SDPA ve greedy üretim kullandı. Model dosyaları doğrudan resmî kaynaktan edinilir. Kesin tarihsel istemler, ham metin ve eğitim token dizileri paket dışında olduğu için model denemeleri ayrı hak denetiminden geçmiş yerel girdiler gerektirir. Yeni girdilerle yapılan çalışma kavramsal tekrar sayılır. [Kurulum komutları ve girdi şeması](REPRODUCE.en.md)

Tarihsel birebir eğitim tekrarı önceden dondurulmuş aktivasyonları ve özgün toplu hesaplamayı kullanıyordu. Bağımsız betik bunları yeniden hesaplar. Bit düzeyinde eşdeğerlik ve tam çöküş adımı iddia edilmez. F, diğer onarım kolları ve tam başlık/EOS deneylerinin kapsamı sayısal kanıt düzeyindedir. 0.1.0 yayın hazırlığında çevrimdışı doğrulayıcı çalıştırıldı; model komutları ve eğitim çalıştırılmamıştı. Düzeltilen 0.1.1 koduyla yapılan sınırlı gerçek-model çalıştırma testleri CORRECTIONS.md dosyasında kayıtlıdır.

## 0.1.1: girdi doğrulama ve yeni sentetik örnek

Düzeltilen komut artık eğitim girdilerini doğrudan ilgili fonksiyona aktarır ve geçersiz girdileri model yüklemeden reddeder.

```sh
python3 -B reproduction/run.py validate-inputs collapse examples/synthetic-smoke.json --steps 1
python3 -B reproduction/run.py collapse ../public-qwen ../smoke-result.json --inputs examples/synthetic-smoke.json --steps 1 --skip-transfer
```

Örnek, tarihsel veri değildir. Yeni istem ve olumsuz hedeflerle kavramsal sınama yapılabilir; belirli bir sonuç garanti edilmez. [Örnek](examples/README.md) · [Düzeltme kaydı](CORRECTIONS.md). Çevrimdışı testler sinirsel hesap yerine taklit model çağrılarıyla komut ve girdi akışını sınar.
